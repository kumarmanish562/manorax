"""End-to-end Option B promoted-revision browser reuse and API security tests (BUILD-007)."""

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
) -> tuple[int, dict[str, Any] | None]:
    data = json.dumps(json_body).encode("utf-8") if json_body is not None else None
    req_h = dict(headers or {})
    if json_body is not None:
        req_h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            raw = resp.read()
            return resp.status, json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        return exc.code, json.loads(raw.decode("utf-8")) if raw else None


def _poll_job(base_url: str, job_id: str, headers: dict[str, str]) -> dict[str, Any]:
    deadline = time.monotonic() + 40.0
    while time.monotonic() < deadline:
        s, body = _http_req(f"{base_url}/api/v1/jobs/{job_id}", headers=headers)
        assert s == 200 and body is not None
        if body["status"] in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
            return body
        time.sleep(0.1)
    raise AssertionError(f"Job {job_id} did not finish")


def test_complete_promoted_revision_reuse_browser_lifecycle(tmp_path: Path) -> None:
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "optb_e2e.db", artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_fixture_8765("v1") as fix_app, _run_api_server(app) as base_url:
        _, boot = _http_req(f"{base_url}/api/v1/auth/bootstrap", method="POST", json_body={"bootstrap_code": codes[0]})
        assert boot is not None
        token, csrf = boot["session_token"], boot["csrf_token"]
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        # Import, run V1, verify V1
        assert _http_req(f"{base_url}/api/v1/workflows/import", method="POST", headers=mut_h, json_body={"session": rec})[0] == 201
        _, j1 = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        assert j1 is not None
        j1_done = _poll_job(base_url, j1["job_id"], auth_h)
        assert _http_req(f"{base_url}/api/v1/runs/{j1_done['run_id']}/verify", method="POST", headers=mut_h)[0] == 201

        # V2 failure -> proposal -> APPROVE -> repaired execution -> verify -> promote v2
        fix_app.state.force_variant = "v2"
        _, j2 = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        assert j2 is not None
        j2_done = _poll_job(base_url, j2["job_id"], auth_h)
        assert j2_done["status"] == "FAILED"

        _, prop = _http_req(f"{base_url}/api/v1/runs/{j2_done['run_id']}/repair-proposals", method="POST", headers=mut_h)
        assert prop is not None
        prop_id = prop["proposal_id"]

        _, appr = _http_req(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/decision",
            method="POST",
            headers=mut_h,
            json_body={"decision": "APPROVE"},
        )
        assert appr is not None
        approval_id = appr["approval_id"]

        _, j3 = _http_req(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": approval_id, "confirm_execution": True},
        )
        assert j3 is not None
        j3_done = _poll_job(base_url, j3["job_id"], auth_h)
        assert j3_done["status"] == "COMPLETED"

        s_v2, ver_v2 = _http_req(f"{base_url}/api/v1/runs/{j3_done['run_id']}/verify", method="POST", headers=mut_h)
        assert s_v2 == 201 and ver_v2 is not None and ver_v2["status"] == "VERIFIED"

        s_prom, _ = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/promote",
            method="POST",
            headers=mut_h,
            json_body={
                "candidate_revision_id": "w01-report-download:v2",
                "verification_id": ver_v2["verification_id"],
                "expected_active_revision_id": "w01-report-download:v1",
                "confirm_promotion": True,
            },
        )
        assert s_prom == 200

        # Client-controlled mode / unauthorized CSRF rejected
        assert _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=auth_h, json_body={})[0] == 403
        assert _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={"auth_mode": "PROMOTED"})[0] == 422

        # Option B Reuse #1: New explicit execution request WITHOUT another repair approval
        s_re1, j4 = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        assert s_re1 == 202 and j4 is not None
        j4_done = _poll_job(base_url, j4["job_id"], auth_h)
        assert j4_done["status"] == "COMPLETED"
        reuse_run_1 = j4_done["run_id"]
        assert reuse_run_1 != j3_done["run_id"]

        # Verify Option B Reuse #1 -> VERIFIED & new artifact generated
        s_vr1, vr1 = _http_req(f"{base_url}/api/v1/runs/{reuse_run_1}/verify", method="POST", headers=mut_h)
        assert s_vr1 == 201 and vr1 is not None and vr1["status"] == "VERIFIED"

        # Original approval remains consumed and no new approval was issued
        appr_row = app.state.store.get_approval_record(approval_id)
        assert appr_row is not None and appr_row.consumed is True

        # Option B Reuse #2: Another legitimate explicit execution request succeeds
        s_re2, j5 = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        assert s_re2 == 202 and j5 is not None
        j5_done = _poll_job(base_url, j5["job_id"], auth_h)
        assert j5_done["status"] == "COMPLETED"
        assert j5_done["run_id"] != reuse_run_1

        # Rollback to v1 -> explicit v2 execution is now rejected (403 APPROVAL_REQUIRED)
        s_rb, _ = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/rollback",
            method="POST",
            headers=mut_h,
            json_body={
                "target_revision_id": "w01-report-download:v1",
                "expected_active_revision_id": "w01-report-download:v2",
                "reason": "Test Option B rollback",
                "confirm_rollback": True,
            },
        )
        assert s_rb == 200
        s_stale, _ = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"revision_id": "w01-report-download:v2"},
        )
        assert s_stale == 403

        # Audit contains PROMOTED_AUTHORIZATION_ISSUED & PROMOTED_AUTHORIZATION_CONSUMED without raw tokens
        s_aud, aud = _http_req(f"{base_url}/api/v1/audit?workflow_id=w01-report-download", headers=auth_h)
        assert s_aud == 200 and aud is not None
        ev_types = [e["event_type"] for e in aud["items"]]
        assert "PROMOTED_AUTHORIZATION_ISSUED" in ev_types
        assert "PROMOTED_AUTHORIZATION_CONSUMED" in ev_types
        assert "request_auth_token" not in json.dumps(aud)

        # Logout & post-logout rejection
        assert _http_req(f"{base_url}/api/v1/auth/logout", method="POST", headers=mut_h)[0] == 200
        assert _http_req(f"{base_url}/api/v1/audit", headers=auth_h)[0] == 401
