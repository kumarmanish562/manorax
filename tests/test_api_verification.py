"""Automated API tests for independent outcome verification (BUILD-006)."""

from __future__ import annotations

import hashlib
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

import uvicorn

from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.execution_schemas import ArtifactRef, RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.schemas import Workflow

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
ORACLE_CSV_PATH = Path(__file__).resolve().parent / "fixtures" / "sales-2026-11.csv"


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
) -> tuple[int, dict[str, Any] | None]:
    data = json.dumps(json_body).encode("utf-8") if json_body is not None else None
    req_h = dict(headers or {})
    if json_body is not None:
        req_h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            raw = resp.read()
            return resp.status, json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        return exc.code, json.loads(raw.decode("utf-8")) if raw else None


def test_verification_api_verified_wrong_output_tampered_and_security(tmp_path: Path) -> None:
    codes: list[str] = []
    art_root = tmp_path / "artifacts"
    app = create_app(
        AppConfig(db_path=tmp_path / "ver.db", artifacts_dir=art_root),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )

    with _run_api_server(app) as base_url:
        _, boot_b = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": codes[0]},
        )
        assert boot_b is not None
        token, csrf = boot_b["session_token"], boot_b["csrf_token"]
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
        app.state.store.save_initial_workflow(wf)
        wf_hash = compute_workflow_hash(wf)
        pol_hash = compute_policy_hash(RuntimePolicy())
        steps = [
            StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-4", action="download", locator="#export-csv", status="passed", dispatch_state="completed"),
        ]

        # 1. Valid oracle CSV -> VERIFIED
        dir_ok = art_root / "run-ok"
        dir_ok.mkdir(parents=True)
        ok_bytes = ORACLE_CSV_PATH.read_bytes()
        (dir_ok / "sales-2026-11.csv").write_bytes(ok_bytes)
        app.state.store.record_run_result(
            RunResult(
                run_id="run-ok",
                workflow_id=wf.workflow_id,
                workflow_version=1,
                workflow_hash=wf_hash,
                policy_id="w01-local-demo-v1",
                policy_hash=pol_hash,
                status="ACTIONS_COMPLETED",
                steps=steps,
                artifacts=[ArtifactRef(artifact_id="report", relative_path="sales-2026-11.csv", size_bytes=len(ok_bytes), sha256=hashlib.sha256(ok_bytes).hexdigest())],
            ),
            dir_ok,
        )

        # Unauthenticated & missing CSRF rejected
        s_u, _ = _http_request(f"{base_url}/api/v1/runs/run-ok/verify", method="POST")
        assert s_u == 401
        s_nc, _ = _http_request(f"{base_url}/api/v1/runs/run-ok/verify", method="POST", headers=auth_h)
        assert s_nc == 403
        s_404, _ = _http_request(f"{base_url}/api/v1/runs/run-ok/verification", headers=auth_h)
        assert s_404 == 404

        s_v1, v1_b = _http_request(f"{base_url}/api/v1/runs/run-ok/verify", method="POST", headers=mut_h)
        assert s_v1 == 201 and v1_b is not None
        assert v1_b["status"] == "VERIFIED"
        assert v1_b["observed_row_count"] == 3
        assert v1_b["observed_total_amount"] == "37900"

        # Repeated verification returns existing record (200)
        s_v1_rep, v1_rep = _http_request(f"{base_url}/api/v1/runs/run-ok/verify", method="POST", headers=mut_h)
        assert s_v1_rep == 200 and v1_rep is not None and v1_rep["verification_id"] == v1_b["verification_id"]

        # GET /verification
        s_get, v1_get = _http_request(f"{base_url}/api/v1/runs/run-ok/verification", headers=auth_h)
        assert s_get == 200 and v1_get == v1_b

        # 2. Wrong CSV content (decoy total 37900, wrong records) -> NOT_VERIFIED
        dir_wrong = art_root / "run-wrong"
        dir_wrong.mkdir(parents=True)
        wrong_bytes = (
            b"report_id,period,category,region,amount\n"
            b"RPT-001,2026-11,sales,East,12500\n"
            b"RPT-002,2026-11,sales,South,9800\n"
            b"RPT-003,2026-11,sales,West,15600\n"
        )
        (dir_wrong / "sales-2026-11.csv").write_bytes(wrong_bytes)
        app.state.store.record_run_result(
            RunResult(
                run_id="run-wrong",
                workflow_id=wf.workflow_id,
                workflow_version=1,
                workflow_hash=wf_hash,
                policy_id="w01-local-demo-v1",
                policy_hash=pol_hash,
                status="ACTIONS_COMPLETED",
                steps=steps,
                artifacts=[ArtifactRef(artifact_id="report", relative_path="sales-2026-11.csv", size_bytes=len(wrong_bytes), sha256=hashlib.sha256(wrong_bytes).hexdigest())],
            ),
            dir_wrong,
        )
        s_vw, vw_b = _http_request(f"{base_url}/api/v1/runs/run-wrong/verify", method="POST", headers=mut_h)
        assert s_vw == 201 and vw_b is not None
        assert vw_b["status"] == "NOT_VERIFIED"
        assert vw_b["promotion_eligible"] is False
        assert vw_b["failure_code"] == "FIELD_VALUE_MISMATCH"
