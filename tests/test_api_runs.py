"""Automated API, security, and real-browser execution tests for BUILD-004."""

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

from fixture.app import create_app as create_fixture_app

from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.api.services.execution_worker import ExecutionTask
from manorax.db_models import WorkflowModel, WorkflowRevisionModel
from manorax.execution_schemas import RunResult, RuntimePolicy, StepResult
from manorax.generator import canonical_workflow_json, compute_workflow_hash
from manorax.repair import build_repaired_candidate_workflow
from manorax.schemas import Workflow

RECORDER_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "recorder-session-v1.json"
WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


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
        raise RuntimeError(f"API server failed to start on {base_url}")

    try:
        yield base_url
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


def _http_request(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    json_body: dict[str, Any] | None = None,
) -> tuple[int, dict[str, str], dict[str, Any] | None]:
    data = json.dumps(json_body).encode("utf-8") if json_body is not None else None
    req_headers = dict(headers or {})
    if json_body is not None:
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            raw = resp.read()
            return resp.status, resp_headers, json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        resp_headers = {k.lower(): v for k, v in exc.headers.items()}
        raw = exc.read()
        return exc.code, resp_headers, json.loads(raw.decode("utf-8")) if raw else None


def _bootstrap_session(base_url: str, code: str) -> tuple[str, str]:
    status, _, body = _http_request(
        f"{base_url}/api/v1/auth/bootstrap",
        method="POST",
        json_body={"bootstrap_code": code},
    )
    assert status == 200 and body is not None
    return body["session_token"], body["csrf_token"]


def test_runs_and_jobs_api_security_validation_and_concurrency(tmp_path: Path) -> None:
    started = threading.Event()
    release = threading.Event()

    def _runner(task: ExecutionTask) -> RunResult:
        started.set()
        release.wait(timeout=5.0)
        return RunResult(
            run_id=task.run_id,
            workflow_id=task.workflow.workflow_id,
            workflow_version=task.workflow.version,
            workflow_hash=task.workflow_hash,
            policy_id=task.policy.policy_id,
            policy_hash="0" * 64,
            status="ACTIONS_COMPLETED",
            steps=[StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed")],
        )

    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "api_runs.db", artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
        worker_runner=_runner,
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_api_server(app) as base_url:
        # Unauthenticated rejections
        for method, path in (
            ("POST", "/api/v1/workflows/w01-report-download/runs"),
            ("GET", "/api/v1/runs"),
            ("GET", "/api/v1/runs/run-missing"),
            ("GET", "/api/v1/jobs/job-missing"),
        ):
            s, _, _ = _http_request(
                f"{base_url}{path}",
                method=method,
                json_body={} if method == "POST" else None,
            )
            assert s == 401

        token, csrf = _bootstrap_session(base_url, codes[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        # Import workflow
        s_imp, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_h,
            json_body={"session": rec},
        )
        assert s_imp == 201

        # Missing & invalid CSRF
        s_nc, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=auth_h,
            json_body={},
        )
        assert s_nc == 403
        s_bc, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers={"X-Manorax-Token": token, "X-CSRF-Token": "bad"},
            json_body={},
        )
        assert s_bc == 403

        # Untrusted Origin rejected
        s_orig, _, _ = _http_request(
            f"{base_url}/api/v1/runs",
            headers={"X-Manorax-Token": token, "Origin": "http://evil.com"},
        )
        assert s_orig == 403

        # Unknown workflow / revision / arbitrary payload
        s_uw, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/no-such-wf/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_uw == 404

        s_ur, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"revision_id": "w01-report-download:v99"},
        )
        assert s_ur == 404

        s_arb, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"script": "alert(1)", "approved": True},
        )
        assert s_arb == 422

        # Cross-workflow revision rejected & v2 APPROVAL_REQUIRED rejected
        wf_v1 = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
        cand = build_repaired_candidate_workflow(wf_v1, "#download-report")
        with app.state.store.session_factory() as s_db:
            s_db.add(WorkflowModel(workflow_id="other-wf", name="Other", active_revision_id=None, created_at="2026-12-23T00:00:00Z"))
            s_db.add(
                WorkflowRevisionModel(
                    revision_id="other-wf:v1",
                    workflow_id="other-wf",
                    version=1,
                    workflow_hash="0" * 64,
                    parent_revision_id=None,
                    repair_proposal_id=None,
                    lifecycle_status="ACTIVE",
                    workflow_json="{}",
                    created_at="2026-12-23T00:00:00Z",
                )
            )
            s_db.add(
                WorkflowRevisionModel(
                    revision_id="w01-report-download:v2",
                    workflow_id="w01-report-download",
                    version=2,
                    workflow_hash=compute_workflow_hash(cand),
                    parent_revision_id="w01-report-download:v1",
                    repair_proposal_id=None,
                    lifecycle_status="PROPOSED",
                    workflow_json=canonical_workflow_json(cand),
                    created_at="2026-12-23T00:00:00Z",
                )
            )
            s_db.commit()

        s_cw, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"revision_id": "other-wf:v1"},
        )
        assert s_cw == 404

        s_appr, _, appr_b = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"revision_id": "w01-report-download:v2"},
        )
        assert s_appr == 403 and appr_b is not None and "APPROVAL_REQUIRED" in appr_b["message"]

        # Valid execution (202 Accepted) & concurrent 409 EXECUTION_BUSY
        s_ok, _, job_b = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"revision_id": "w01-report-download:v1"},
        )
        assert s_ok == 202 and job_b is not None
        assert job_b["status"] == "QUEUED"
        job_id = job_b["job_id"]
        assert started.wait(timeout=3.0)

        s_busy, _, busy_b = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_busy == 409 and busy_b is not None and busy_b["error_code"] == "EXECUTION_BUSY"

        release.set()
        deadline = time.monotonic() + 5.0
        run_id: str | None = None
        while time.monotonic() < deadline:
            sj, _, jb = _http_request(f"{base_url}/api/v1/jobs/{job_id}", headers=auth_h)
            assert sj == 200 and jb is not None
            if jb["status"] == "COMPLETED":
                run_id = jb["run_id"]
                break
            time.sleep(0.05)
        assert run_id is not None

        # Run list, run detail (no filesystem run_dir), 404 for unknown run/job/artifact download
        sr, _, rl_b = _http_request(f"{base_url}/api/v1/runs", headers=auth_h)
        assert sr == 200 and rl_b is not None and rl_b["total"] == 1

        sd, _, rd_b = _http_request(f"{base_url}/api/v1/runs/{run_id}", headers=auth_h)
        assert sd == 200 and rd_b is not None
        assert rd_b["status"] == "ACTIONS_COMPLETED"
        assert "run_dir" not in rd_b

        s_miss_j, _, _ = _http_request(f"{base_url}/api/v1/jobs/job-missing", headers=auth_h)
        assert s_miss_j == 404
        s_miss_r, _, _ = _http_request(f"{base_url}/api/v1/runs/run-missing", headers=auth_h)
        assert s_miss_r == 404
        s_no_art, _, _ = _http_request(f"{base_url}/api/v1/runs/{run_id}/artifacts/report", headers=auth_h)
        assert s_no_art == 404


def _execute_and_poll_via_api(tmp_path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "real_runs.db", artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))
    with _run_api_server(app) as base_url:
        token, csrf = _bootstrap_session(base_url, codes[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        s_imp, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_h,
            json_body={"session": rec},
        )
        assert s_imp == 201

        s_run, _, job_b = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_run == 202 and job_b is not None
        job_id = job_b["job_id"]

        deadline = time.monotonic() + 60.0
        final_job: dict[str, Any] | None = None
        while time.monotonic() < deadline:
            sj, _, jb = _http_request(f"{base_url}/api/v1/jobs/{job_id}", headers=auth_h)
            assert sj == 200 and jb is not None
            if jb["status"] in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
                final_job = jb
                break
            time.sleep(0.1)
        assert final_job is not None and final_job["run_id"] is not None

        sr, _, run_b = _http_request(f"{base_url}/api/v1/runs/{final_job['run_id']}", headers=auth_h)
        assert sr == 200 and run_b is not None
        return final_job, run_b


@contextmanager
def _run_fixture_8765(default_variant: str = "v1") -> Iterator[str]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        if sock.connect_ex(("127.0.0.1", 8765)) == 0:
            pytest.skip("Port 8765 is already in use.")
    app = create_fixture_app(default_variant=default_variant, force_variant=default_variant)
    config = uvicorn.Config(app, host="127.0.0.1", port=8765, log_level="warning", timeout_graceful_shutdown=1)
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
        raise RuntimeError("Fixture server failed to start on 8765")
    try:
        yield "http://127.0.0.1:8765"
    finally:
        server.should_exit = True
        server.force_exit = True
        for srv in getattr(server, "servers", []):
            srv.close()
        thread.join(timeout=5.0)
        wait_deadline = time.monotonic() + 5.0
        while time.monotonic() < wait_deadline:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                if sock.connect_ex(("127.0.0.1", 8765)) != 0:
                    break
            time.sleep(0.05)


def test_real_browser_v1_execution_through_runs_api(tmp_path: Path) -> None:
    with _run_fixture_8765("v1"):
        job_b, run_b = _execute_and_poll_via_api(tmp_path)
        assert job_b["status"] == "COMPLETED"
        assert run_b["status"] == "ACTIONS_COMPLETED"
        assert len(run_b["artifacts"]) == 1


def test_real_browser_v2_failure_through_runs_api(tmp_path: Path) -> None:
    with _run_fixture_8765("v2"):
        job_b, run_b = _execute_and_poll_via_api(tmp_path)
        assert job_b["status"] == "FAILED"
        assert run_b["status"] == "FAILED"
        assert run_b["failure_code"] == "LOCATOR_NOT_FOUND"
