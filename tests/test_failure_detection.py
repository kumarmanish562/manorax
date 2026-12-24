"""Tests for P-EXP-004 deterministic execution and P-EXP-005 controlled failure detection."""

from __future__ import annotations

import copy
import json
import socket
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest
import uvicorn

from fixture.app import create_app
from manorax.execution_schemas import RunResult, RuntimePolicy, StepResult
from manorax.executor import execute_workflow
from manorax.failure_detection import evaluate_repair_eligibility
from manorax.generator import compute_workflow_hash
from manorax.schemas import Workflow

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_workflow() -> Workflow:
    data = json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8"))
    return Workflow.model_validate(data, strict=True)


def _is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) != 0


@contextmanager
def _run_fixture_8765() -> Iterator[Any]:
    if not _is_port_free(8765):
        pytest.skip("Port 8765 is already in use; skipping 127.0.0.1:8765 browser test.")
    app = create_app(default_variant="v1", force_variant=None)
    config = uvicorn.Config(app, host="127.0.0.1", port=8765, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=1.0) as resp:
                if resp.status == 200:
                    break
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(0.05)
    else:
        server.should_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError("Fixture server failed to start on 127.0.0.1:8765")

    try:
        yield app
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


def test_real_browser_v1_success_then_v2_controlled_locator_failure(tmp_path: Path) -> None:
    workflow = _load_workflow()
    original_hash = compute_workflow_hash(workflow)
    policy = RuntimePolicy()

    with _run_fixture_8765() as app:
        # 1. V1 execution succeeds with actual CSV artifact
        v1_dir = tmp_path / "v1-run"
        v1_result = execute_workflow(workflow, policy, v1_dir, run_id="run-v1-001")
        assert v1_result.status == "ACTIONS_COMPLETED"
        assert v1_result.failed_step_id is None
        assert v1_result.failure_code is None
        assert [s.status for s in v1_result.steps] == ["passed", "passed", "passed", "passed"]
        assert len(v1_result.artifacts) == 1
        assert v1_result.artifacts[0].relative_path == "sales-2026-11.csv"
        assert (v1_dir / "sales-2026-11.csv").exists()
        assert v1_result.repair_eligible is False
        assert v1_result.workflow_hash == original_hash

        # 2. Server mutates to V2 while original workflow URL/version/hash remain unchanged
        app.state.force_variant = "v2"
        v2_dir = tmp_path / "v2-run"
        v2_result = execute_workflow(workflow, policy, v2_dir, run_id="run-v2-001")

        assert compute_workflow_hash(workflow) == original_hash
        assert v2_result.workflow_id == workflow.workflow_id
        assert v2_result.workflow_version == workflow.version
        assert v2_result.workflow_hash == original_hash
        assert v2_result.status == "FAILED"
        assert v2_result.failed_step_id == "step-4"
        assert v2_result.failure_code == "LOCATOR_NOT_FOUND"
        assert [s.status for s in v2_result.steps] == ["passed", "passed", "passed", "failed"]

        failed_step = v2_result.steps[3]
        assert failed_step.action == "download"
        assert failed_step.locator == "#export-csv"
        assert failed_step.dispatch_state == "not_dispatched"
        assert failed_step.locator_observation is not None
        assert failed_step.locator_observation.match_count == 0

        assert v2_result.artifacts == []
        assert not (v2_dir / "sales-2026-11.csv").exists()
        assert v2_result.repair_eligible is True
        assert v2_result.repair_ineligibility_reason is None


class _FakeResponse:
    def __init__(self, status: int = 200) -> None:
        self.status = status


class _FakeLocator:
    def __init__(
        self,
        *,
        count: int = 1,
        tag: str = "button",
        role: str | None = "button",
        visible: bool = True,
        enabled: bool = True,
        raise_on_count: Exception | None = None,
        raise_on_eval: Exception | None = None,
    ) -> None:
        self._count = count
        self._tag = tag
        self._role = role
        self._visible = visible
        self._enabled = enabled
        self._raise_on_count = raise_on_count
        self._raise_on_eval = raise_on_eval

    def count(self) -> int:
        if self._raise_on_count:
            raise self._raise_on_count
        return self._count

    def evaluate(self, _script: str, timeout: int = 1000) -> dict[str, Any]:
        if self._raise_on_eval:
            raise self._raise_on_eval
        return {"tag": self._tag, "role": self._role}

    def is_visible(self, timeout: int = 1000) -> bool:
        return self._visible

    def is_enabled(self, timeout: int = 1000) -> bool:
        return self._enabled


class _FakePage:
    def __init__(
        self,
        locators: dict[str, _FakeLocator],
        *,
        final_url: str = "http://127.0.0.1:8765/reports?variant=v1",
        raise_on_click: Exception | None = None,
    ) -> None:
        self._locators = locators
        self.url = final_url
        self._raise_on_click = raise_on_click
        self.click_calls = 0
        self.select_calls = 0
        self.goto_calls = 0

    def goto(self, url: str, wait_until: str = "networkidle", timeout: int = 3000) -> _FakeResponse:
        self.goto_calls += 1
        return _FakeResponse(200)

    def locator(self, selector: str) -> _FakeLocator:
        return self._locators.get(selector, _FakeLocator(count=0))

    def select_option(self, selector: str, value: str, timeout: int = 3000) -> None:
        self.select_calls += 1

    def expect_download(self, timeout: int = 3000) -> Any:
        class _Ctx:
            def __enter__(self) -> Any:
                return self

            def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
                return False

            @property
            def value(self) -> Any:
                raise RuntimeError("No download")

        return _Ctx()

    def click(self, selector: str, timeout: int = 3000) -> None:
        self.click_calls += 1
        if self._raise_on_click:
            raise self._raise_on_click


def _default_fake_locators() -> dict[str, _FakeLocator]:
    return {
        "#report-period": _FakeLocator(count=1, tag="select", role="combobox"),
        "#report-type": _FakeLocator(count=1, tag="select", role="combobox"),
        "#export-csv": _FakeLocator(count=1, tag="button", role="button"),
    }


@pytest.mark.parametrize(
    "case_name,override_export,expected_code",
    [
        ("missing_locator", _FakeLocator(count=0), "LOCATOR_NOT_FOUND"),
        ("ambiguous_locator", _FakeLocator(count=2), "LOCATOR_AMBIGUOUS"),
        ("wrong_element_type", _FakeLocator(count=1, tag="div", role="link"), "ELEMENT_SEMANTICS_MISMATCH"),
        ("hidden_target", _FakeLocator(count=1, tag="button", role="button", visible=False), "ELEMENT_NOT_VISIBLE"),
        ("disabled_target", _FakeLocator(count=1, tag="button", role="button", enabled=False), "ELEMENT_DISABLED"),
        ("pre_dispatch_timeout", _FakeLocator(count=1, raise_on_eval=TimeoutError("timeout")), "PRE_DISPATCH_TIMEOUT"),
    ],
)
def test_preflight_failure_classifications_and_no_dispatch(
    tmp_path: Path, case_name: str, override_export: _FakeLocator, expected_code: str
) -> None:
    workflow = _load_workflow()
    policy = RuntimePolicy()
    locs = _default_fake_locators()
    locs["#export-csv"] = override_export
    page = _FakePage(locs)

    result = execute_workflow(workflow, policy, tmp_path, page_override=page, run_id=f"run-{case_name}")
    assert result.status == "FAILED"
    assert result.failure_code == expected_code
    assert result.failed_step_id == "step-4"
    assert page.click_calls == 0
    assert result.steps[3].dispatch_state == "not_dispatched"
    assert result.artifacts == []
    assert result.repair_eligible is (expected_code == "LOCATOR_NOT_FOUND")


def test_post_dispatch_uncertain_on_dom_mutation_or_download_failure(tmp_path: Path) -> None:
    workflow = _load_workflow()
    policy = RuntimePolicy()
    # Preflight passes, then click raises (DOM mutated or download failed after possible dispatch)
    page = _FakePage(_default_fake_locators(), raise_on_click=TimeoutError("detached during click"))

    result = execute_workflow(workflow, policy, tmp_path, page_override=page, run_id="run-post-dispatch")
    assert result.status == "OUTCOME_UNKNOWN"
    assert result.failure_code == "POST_DISPATCH_UNCERTAIN"
    assert result.steps[3].dispatch_state == "dispatched_or_uncertain"
    assert page.click_calls == 1  # No automatic retry!
    assert result.repair_eligible is False


def test_unexpected_redirect_blocked_and_stops_execution(tmp_path: Path) -> None:
    workflow = _load_workflow()
    policy = RuntimePolicy()
    page = _FakePage(_default_fake_locators(), final_url="https://evil.example/phish")

    result = execute_workflow(workflow, policy, tmp_path, page_override=page, run_id="run-redirect")
    assert result.status == "FAILED"
    assert result.failure_code == "UNEXPECTED_REDIRECT"
    assert result.failed_step_id == "step-1"
    assert len(result.steps) == 1  # Subsequent steps never executed
    assert page.select_calls == 0
    assert page.click_calls == 0
    assert result.repair_eligible is False


def test_policy_and_provenance_blocks(tmp_path: Path) -> None:
    workflow = _load_workflow()
    policy = RuntimePolicy()

    # 1. Provenance mismatch
    res_prov = execute_workflow(
        workflow,
        policy,
        tmp_path,
        expected_workflow_hash="0" * 64,
        run_id="run-prov",
    )
    assert res_prov.status == "BLOCKED"
    assert res_prov.failure_code == "PROVENANCE_MISMATCH"
    assert res_prov.repair_eligible is False

    # 2. Unauthorized origin in policy vs workflow
    bad_origin_policy = RuntimePolicy(allowed_origin="http://127.0.0.1:9999")
    res_origin = execute_workflow(workflow, bad_origin_policy, tmp_path, run_id="run-origin")
    assert res_origin.status == "BLOCKED"
    assert res_origin.failure_code == "UNAUTHORIZED_ORIGIN"
    assert res_origin.repair_eligible is False

    # 3. Unsupported locator in policy
    restricted_policy = RuntimePolicy(
        allowed_locators={
            "#report-period": ("select", "combobox"),
            "#report-type": ("select", "combobox"),
        }
    )
    res_loc = execute_workflow(workflow, restricted_policy, tmp_path, run_id="run-loc")
    assert res_loc.status == "BLOCKED"
    assert res_loc.failure_code == "UNSUPPORTED_LOCATOR"
    assert res_loc.repair_eligible is False

    # 4. Policy value violation
    strict_val_policy = RuntimePolicy(
        allowed_select_values={"#report-period": ("2026-12",), "#report-type": ("sales",)}
    )
    res_val = execute_workflow(workflow, strict_val_policy, tmp_path, run_id="run-val")
    assert res_val.status == "BLOCKED"
    assert res_val.failure_code == "POLICY_VIOLATION"
    assert res_val.repair_eligible is False


def test_stale_artifact_never_reused_on_failure(tmp_path: Path) -> None:
    workflow = _load_workflow()
    policy = RuntimePolicy()
    stale = tmp_path / "sales-2026-11.csv"
    stale.write_text("stale", encoding="utf-8")

    locs = _default_fake_locators()
    locs["#export-csv"] = _FakeLocator(count=0)
    page = _FakePage(locs)

    result = execute_workflow(workflow, policy, tmp_path, page_override=page, run_id="run-stale")
    assert result.status == "FAILED"
    assert result.artifacts == []


def test_repair_eligibility_rejects_dispatched_or_step1_failures() -> None:
    workflow = _load_workflow()
    policy = RuntimePolicy()
    wf_hash = compute_workflow_hash(workflow)

    dispatched_run = RunResult(
        run_id="r1",
        workflow_id=workflow.workflow_id,
        workflow_version=workflow.version,
        workflow_hash=wf_hash,
        policy_id=policy.policy_id,
        policy_hash="a" * 64,
        status="FAILED",
        failed_step_id="step-4",
        failure_code="LOCATOR_NOT_FOUND",
        steps=[
            StepResult(
                step_id="step-4",
                action="download",
                locator="#export-csv",
                status="failed",
                dispatch_state="dispatched_or_uncertain",
                failure_code="LOCATOR_NOT_FOUND",
                source_events=copy.deepcopy(workflow.steps[3].source_events),
            )
        ],
    )
    eligible, reason = evaluate_repair_eligibility(dispatched_run, workflow, policy)
    assert eligible is False
    assert reason is not None
