"""TEST-003 security regression tests: REV-R01, execution binding, approval/Option B, and audit sanitization."""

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

from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.api.services.revision_management_service import _sanitize_audit_detail
from manorax.database import session_scope
from manorax.db_models import ApplicationJobModel, ExecutionReservationModel, WorkflowModel, WorkflowRevisionModel
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.repair import build_repaired_candidate_workflow
from manorax.revision_service import rollback_active_revision
from manorax.schemas import Workflow
from manorax.store import PersistenceConflictError, PersistenceError

RECORDER_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "recorder-session-v1.json"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


@contextmanager
def _run_api_server(app: Any) -> Iterator[str]:
    bind_port = _free_port()
    config = uvicorn.Config(app, host="127.0.0.1", port=bind_port, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    base_url = f"http://127.0.0.1:{bind_port}"
    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"{base_url}/api/v1/health", timeout=1.0) as resp:
                if resp.status == 200:
                    break
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(0.05)
    else:
        server.should_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError("API server failed to start")
    try:
        yield base_url
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


def _http_req(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    json_body: Any = None,
) -> tuple[int, dict[str, Any]]:
    data = None if json_body is None else json.dumps(json_body).encode("utf-8")
    req_h = dict(headers or {})
    if json_body is not None:
        req_h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8")
        return exc.code, json.loads(raw) if raw else {}


def _bootstrap(base_url: str, code: str) -> tuple[str, str]:
    s, body = _http_req(f"{base_url}/api/v1/auth/bootstrap", method="POST", json_body={"bootstrap_code": code})
    assert s == 200
    return body["session_token"], body["csrf_token"]


def _seed_v2_active(app: Any) -> None:
    with session_scope(app.state.store.session_factory) as session:
        wf = session.get(WorkflowModel, "w01-report-download")
        r1 = session.get(WorkflowRevisionModel, "w01-report-download:v1")
        assert wf is not None and r1 is not None
        r1_wf = Workflow.model_validate_json(r1.workflow_json, strict=True)
        v2_wf = build_repaired_candidate_workflow(r1_wf, "#download-report")
        session.add(
            WorkflowRevisionModel(
                revision_id="w01-report-download:v2",
                workflow_id="w01-report-download",
                version=2,
                workflow_hash=r1.workflow_hash,
                workflow_json=v2_wf.model_dump_json(),
                parent_revision_id="w01-report-download:v1",
                lifecycle_status="PROMOTED",
                created_at=r1.created_at,
            )
        )
        session.flush()
        r1.lifecycle_status = "SUPERSEDED"
        wf.active_revision_id = "w01-report-download:v2"


def test_rev_r01_mandatory_rollback_binding_and_stale_execution_rejection(tmp_path: Path) -> None:
    """REV-R01: omitted/null/empty/malformed/stale/cross-workflow expected_active_revision_id rejected."""
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "rev_r01.db", artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_api_server(app) as base_url:
        token, csrf = _bootstrap(base_url, codes[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        s_imp, _ = _http_req(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_h,
            json_body={"session": rec},
        )
        assert s_imp == 201
        _seed_v2_active(app)

        # 1. Omitted expected_active_revision_id -> 422
        s_omit, _ = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/rollback",
            method="POST",
            headers=mut_h,
            json_body={"target_revision_id": "w01-report-download:v1", "reason": "omit test", "confirm_rollback": True},
        )
        assert s_omit == 422

        # 2. Null expected_active_revision_id -> 422
        s_null, _ = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/rollback",
            method="POST",
            headers=mut_h,
            json_body={
                "target_revision_id": "w01-report-download:v1",
                "expected_active_revision_id": None,
                "reason": "null test",
                "confirm_rollback": True,
            },
        )
        assert s_null == 422

        # 3. Empty / malformed expected_active_revision_id -> 422
        for bad_rev in ("", "bad!rev", "x"):
            s_bad, _ = _http_req(
                f"{base_url}/api/v1/workflows/w01-report-download/rollback",
                method="POST",
                headers=mut_h,
                json_body={
                    "target_revision_id": "w01-report-download:v1",
                    "expected_active_revision_id": bad_rev,
                    "reason": "bad test",
                    "confirm_rollback": True,
                },
            )
            assert s_bad == 422

        # 4. Stale / wrong-workflow expected_active_revision_id -> 409
        for stale_rev in ("w01-report-download:v1", "other-wf:v2"):
            s_stale, _ = _http_req(
                f"{base_url}/api/v1/workflows/w01-report-download/rollback",
                method="POST",
                headers=mut_h,
                json_body={
                    "target_revision_id": "w01-report-download:v1",
                    "expected_active_revision_id": stale_rev,
                    "reason": "stale test",
                    "confirm_rollback": True,
                },
            )
            assert s_stale == 409

        # Confirm active revision unchanged & zero REVISION_ROLLED_BACK audit events
        s_wf, wf_body = _http_req(f"{base_url}/api/v1/workflows/w01-report-download", headers=auth_h)
        assert s_wf == 200 and wf_body["active_revision_id"] == "w01-report-download:v2"
        s_aud, aud_body = _http_req(
            f"{base_url}/api/v1/audit?workflow_id=w01-report-download&event_type=REVISION_ROLLED_BACK",
            headers=auth_h,
        )
        assert s_aud == 200 and aud_body["total"] == 0

        # 5. Stale execution request creates zero jobs/reservations
        s_stale_run, _ = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"revision_id": "w01-report-download:v1"},
        )
        assert s_stale_run == 409
        with session_scope(app.state.store.session_factory) as session:
            assert session.query(ApplicationJobModel).count() == 0
            assert session.query(ExecutionReservationModel).count() == 0

        # 6. Deterministic concurrent rollback: only one succeeds, second raises PersistenceConflictError
        barrier = threading.Barrier(2)
        outcomes: list[str] = []

        def _worker_rb() -> None:
            barrier.wait(timeout=5.0)
            try:
                rollback_active_revision(
                    app.state.store,
                    workflow_id="w01-report-download",
                    target_revision_id="w01-report-download:v1",
                    expected_active_revision_id="w01-report-download:v2",
                    authorized_by="owner",
                )
                outcomes.append("OK")
            except (PersistenceConflictError, PersistenceError):
                outcomes.append("CONFLICT")

        t1 = threading.Thread(target=_worker_rb)
        t2 = threading.Thread(target=_worker_rb)
        t1.start()
        t2.start()
        t1.join(timeout=10.0)
        t2.join(timeout=10.0)
        assert sorted(outcomes) == ["CONFLICT", "OK"]


def test_audit_sanitization_and_executor_approval_boundary(tmp_path: Path) -> None:
    """Verify recursive audit redaction and direct executor APPROVAL_REQUIRED enforcement."""
    nested = json.dumps(
        {
            "nonce": "secret-1",
            "nested": {"session_token": "secret-2", "csrf_token": "secret-3"},
            "items": [{"bootstrap_code": "secret-4", "ok": "visible"}],
        }
    )
    sanitized = _sanitize_audit_detail(nested)
    assert sanitized["nonce"] == "[REDACTED]"
    assert sanitized["nested"]["session_token"] == "[REDACTED]"
    assert sanitized["nested"]["csrf_token"] == "[REDACTED]"
    assert sanitized["items"][0]["bootstrap_code"] == "[REDACTED]"
    assert sanitized["items"][0]["ok"] == "visible"

    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))
    from manorax.generator import generate_workflow
    from manorax.schemas import RecorderSession

    orig_wf = generate_workflow(RecorderSession.model_validate(rec, strict=True))
    cand_wf = build_repaired_candidate_workflow(orig_wf, "#download-report")
    res = execute_workflow(cand_wf, RuntimePolicy(), tmp_path / "blocked")
    assert res.status == "BLOCKED" and res.failure_code == "APPROVAL_REQUIRED"
