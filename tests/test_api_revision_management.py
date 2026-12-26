"""End-to-end browser verification, promotion, rollback, and APPROVAL_REQUIRED tests (BUILD-006)."""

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

import pytest
import uvicorn

from fixture.app import create_app as create_fixture_app
from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.repair import build_repaired_candidate_workflow
from manorax.schemas import Workflow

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
        raise RuntimeError(f"API server failed to start on {base_url}")

    try:
        yield base_url
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


@contextmanager
def _run_fixture_8765(default_variant: str = "v1") -> Iterator[Any]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        if sock.connect_ex(("127.0.0.1", 8765)) == 0:
            pytest.skip("Port 8765 is already in use.")
    app = create_fixture_app(default_variant=default_variant, force_variant=default_variant)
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
        raise RuntimeError("Fixture server failed to start on 8765")
    try:
        yield app
    finally:
        server.should_exit = True
        server.force_exit = True
        for srv in getattr(server, "servers", []):
            srv.close()
        thread.join(timeout=5.0)


def _http_req(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    json_body: dict[str, Any] | None = None,
) -> tuple[int, bytes]:
    data = json.dumps(json_body).encode("utf-8") if json_body is not None else None
    req_h = dict(headers or {})
    if json_body is not None:
        req_h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def _poll_job(base_url: str, job_id: str, headers: dict[str, str]) -> dict[str, Any]:
    deadline = time.monotonic() + 60.0
    while time.monotonic() < deadline:
        s, raw = _http_req(f"{base_url}/api/v1/jobs/{job_id}", headers=headers)
        assert s == 200
        body = json.loads(raw.decode("utf-8"))
        if body["status"] in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
            return body
        time.sleep(0.1)
    raise AssertionError(f"Job {job_id} did not finish")


def test_complete_end_to_end_verification_promotion_rollback_and_approval_boundary(tmp_path: Path) -> None:
    codes: list[str] = []
    art_root = tmp_path / "artifacts"
    app = create_app(
        AppConfig(db_path=tmp_path / "e2e.db", artifacts_dir=art_root),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_fixture_8765("v1") as fix_app, _run_api_server(app) as base_url:
        _, boot_raw = _http_req(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": codes[0]},
        )
        boot = json.loads(boot_raw.decode("utf-8"))
        token, csrf = boot["session_token"], boot["csrf_token"]
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        # Import & run V1
        s_imp, _ = _http_req(f"{base_url}/api/v1/workflows/import", method="POST", headers=mut_h, json_body={"session": rec})
        assert s_imp == 201
        _, j1_raw = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        j1_done = _poll_job(base_url, json.loads(j1_raw.decode("utf-8"))["job_id"], auth_h)
        assert j1_done["status"] == "COMPLETED"

        # Verify V1 outcome
        s_v1, v1_raw = _http_req(f"{base_url}/api/v1/runs/{j1_done['run_id']}/verify", method="POST", headers=mut_h)
        assert s_v1 == 201 and json.loads(v1_raw.decode("utf-8"))["status"] == "VERIFIED"

        # Switch fixture to V2 -> fail -> proposal -> APPROVE -> repaired execution
        fix_app.state.force_variant = "v2"
        _, j2_raw = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        j2_done = _poll_job(base_url, json.loads(j2_raw.decode("utf-8"))["job_id"], auth_h)
        assert j2_done["status"] == "FAILED"

        s_prop, prop_raw = _http_req(f"{base_url}/api/v1/runs/{j2_done['run_id']}/repair-proposals", method="POST", headers=mut_h)
        assert s_prop == 201
        prop_id = json.loads(prop_raw.decode("utf-8"))["proposal_id"]

        s_app, app_raw = _http_req(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/decision",
            method="POST",
            headers=mut_h,
            json_body={"decision": "APPROVE"},
        )
        assert s_app == 200
        approval_id = json.loads(app_raw.decode("utf-8"))["approval_id"]

        _, j3_raw = _http_req(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": approval_id, "confirm_execution": True},
        )
        j3_done = _poll_job(base_url, json.loads(j3_raw.decode("utf-8"))["job_id"], auth_h)
        assert j3_done["status"] == "COMPLETED"
        repaired_run_id = j3_done["run_id"]

        # Verify repaired run
        s_v2, v2_raw = _http_req(f"{base_url}/api/v1/runs/{repaired_run_id}/verify", method="POST", headers=mut_h)
        assert s_v2 == 201
        v2_body = json.loads(v2_raw.decode("utf-8"))
        assert v2_body["status"] == "VERIFIED" and v2_body["promotion_eligible"] is True

        # Download validated artifact & confirm SHA-256
        s_meta, meta_raw = _http_req(f"{base_url}/api/v1/runs/{repaired_run_id}/artifacts", headers=auth_h)
        assert s_meta == 200
        meta_item = json.loads(meta_raw.decode("utf-8"))["items"][0]
        s_dl, dl_bytes = _http_req(f"{base_url}/api/v1/runs/{repaired_run_id}/artifacts/report", headers=auth_h)
        assert s_dl == 200
        assert len(dl_bytes) == meta_item["size_bytes"]
        assert hashlib.sha256(dl_bytes).hexdigest() == meta_item["sha256"]

        # Unverified / wrong verification promotion rejected
        s_bad_prom, _ = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/promote",
            method="POST",
            headers=mut_h,
            json_body={
                "candidate_revision_id": "w01-report-download:v2",
                "verification_id": json.loads(v1_raw.decode("utf-8"))["verification_id"],
                "confirm_promotion": True,
            },
        )
        assert s_bad_prom == 409

        # Valid promotion -> active revision becomes v2
        s_prom, prom_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/promote",
            method="POST",
            headers=mut_h,
            json_body={
                "candidate_revision_id": "w01-report-download:v2",
                "verification_id": v2_body["verification_id"],
                "expected_active_revision_id": "w01-report-download:v1",
                "confirm_promotion": True,
            },
        )
        assert s_prom == 200 and json.loads(prom_raw.decode("utf-8"))["lifecycle_status"] == "PROMOTED"

        # Promoted revision execution via Option B succeeds (202 -> COMPLETED) without new approval
        s_opt_b, opt_b_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_opt_b == 202
        j4_done = _poll_job(base_url, json.loads(opt_b_raw.decode("utf-8"))["job_id"], auth_h)
        assert j4_done["status"] == "COMPLETED"

        # Direct Python executor boundary also remains APPROVAL_REQUIRED
        v1_wf = app.state.store.get_workflow_revision("w01-report-download:v1")
        cand_wf: Workflow = build_repaired_candidate_workflow(v1_wf, "#download-report")
        direct_res = execute_workflow(cand_wf, RuntimePolicy(), tmp_path / "direct_blocked")
        assert direct_res.status == "BLOCKED" and direct_res.failure_code == "APPROVAL_REQUIRED"

        # Audit history contains lifecycle events
        s_aud, aud_raw = _http_req(f"{base_url}/api/v1/audit?workflow_id=w01-report-download", headers=auth_h)
        assert s_aud == 200
        aud_types = [ev["event_type"] for ev in json.loads(aud_raw.decode("utf-8"))["items"]]
        assert "WORKFLOW_CREATED" in aud_types
        assert "VERIFICATION_COMPLETED" in aud_types
        assert "REVISION_PROMOTED" in aud_types

        # Rollback to v1 -> active becomes v1
        s_rb, rb_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/rollback",
            method="POST",
            headers=mut_h,
            json_body={
                "target_revision_id": "w01-report-download:v1",
                "expected_active_revision_id": "w01-report-download:v2",
                "reason": "Owner rollback test",
                "confirm_rollback": True,
            },
        )
        assert s_rb == 200 and json.loads(rb_raw.decode("utf-8"))["revision_id"] == "w01-report-download:v1"

        # Logout & post-logout rejection
        s_lo, _ = _http_req(f"{base_url}/api/v1/auth/logout", method="POST", headers=mut_h)
        assert s_lo == 200
        s_post, _ = _http_req(f"{base_url}/api/v1/audit", headers=auth_h)
        assert s_post == 401
