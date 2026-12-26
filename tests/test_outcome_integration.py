"""Real Playwright browser integration tests for P-EXP-008 and P-EXP-010."""

from __future__ import annotations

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
from manorax.approval import ApprovalStore
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.generator import compute_workflow_hash
from manorax.repair import discover_v2_candidates, evaluate_and_propose_repair
from manorax.schemas import Workflow
from manorax.verifier import verify_run_outcome

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) != 0


def _wait_port_free(port: int, timeout: float = 15.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if _is_port_free(port):
            return True
        time.sleep(0.1)
    return _is_port_free(port)


@contextmanager
def _run_fixture_8765() -> Iterator[Any]:
    if not _wait_port_free(8765):
        pytest.skip("Port 8765 is already in use; skipping 127.0.0.1:8765 browser test.")
    app = create_app(default_variant="v1", force_variant=None)
    config = uvicorn.Config(
        app,
        host="127.0.0.1",
        port=8765,
        log_level="warning",
        timeout_graceful_shutdown=1,
    )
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
        server.force_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError("Fixture server failed to start on 127.0.0.1:8765")

    try:
        yield app
    finally:
        server.should_exit = True
        server.force_exit = True
        for srv in getattr(server, "servers", []):
            srv.close()
        thread.join(timeout=5.0)
        _wait_port_free(8765, timeout=5.0)


def test_real_browser_v1_outcome_verified(tmp_path: Path) -> None:
    wf = _load_workflow()
    orig_hash = compute_workflow_hash(wf)
    pol = RuntimePolicy()
    run_dir = tmp_path / "v1"

    with _run_fixture_8765():
        run_res = execute_workflow(wf, pol, run_dir, run_id="int-v1-001")
        assert run_res.status == "ACTIONS_COMPLETED"
        assert (run_dir / "sales-2026-11.csv").exists()

        ver = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=run_dir)
        assert ver.status == "VERIFIED"
        assert ver.observed_row_count == 3
        assert ver.observed_total_amount == "37900"
        assert compute_workflow_hash(wf) == orig_hash


def test_real_browser_repaired_v2_outcome_verified(tmp_path: Path) -> None:
    orig_wf = _load_workflow()
    orig_hash = compute_workflow_hash(orig_wf)
    pol = RuntimePolicy()
    store = ApprovalStore()

    with _run_fixture_8765() as app:
        app.state.force_variant = "v2"
        fail_res = execute_workflow(orig_wf, pol, tmp_path / "fail", run_id="int-v2-fail")
        assert fail_res.failure_code == "LOCATOR_NOT_FOUND"

        obs = discover_v2_candidates(pol)
        ev = evaluate_and_propose_repair(fail_res, orig_wf, pol, obs)
        assert ev.proposal is not None and ev.candidate_revision is not None
        cand_wf = ev.candidate_revision.workflow

        appr = store.issue_decision(ev.proposal, "APPROVE", original_workflow=orig_wf, policy=pol)
        rep_dir = tmp_path / "repaired"
        rep_res = execute_workflow(
            cand_wf,
            pol,
            rep_dir,
            run_id="int-v2-rep",
            repair_approval=appr,
            approval_store=store,
            repair_proposal=ev.proposal,
            original_workflow=orig_wf,
        )
        assert rep_res.status == "ACTIONS_COMPLETED"

        ver = verify_run_outcome(
            rep_res,
            workflow=cand_wf,
            policy=pol,
            run_dir=rep_dir,
            repair_proposal=ev.proposal,
            repair_approval=appr,
        )
        assert ver.status == "VERIFIED"
        assert ver.promotion_eligible is True
        assert ver.repair_proposal_id == ev.proposal.proposal_id
        assert ver.approval_id == appr.approval_id
        assert compute_workflow_hash(orig_wf) == orig_hash


def test_real_browser_wrong_output_rejected(tmp_path: Path) -> None:
    wf = _load_workflow()
    pol = RuntimePolicy()
    wrong_dir = tmp_path / "wrong"

    with _run_fixture_8765() as app:
        app.state.force_variant = "wrong-output"
        run_res = execute_workflow(wf, pol, wrong_dir, run_id="int-wrong-001")
        assert run_res.status == "ACTIONS_COMPLETED"
        assert (wrong_dir / "sales-2026-11.csv").exists()

        ver = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=wrong_dir)
        assert ver.status == "NOT_VERIFIED"
        assert ver.failure_code == "ROW_COUNT_MISMATCH"
        assert ver.promotion_eligible is False
