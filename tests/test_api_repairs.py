"""Automated API, security, and full self-healing browser tests for BUILD-005."""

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
        with urllib.request.urlopen(req, timeout=10.0) as resp:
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


def _poll_job(base_url: str, job_id: str, headers: dict[str, str]) -> dict[str, Any]:
    deadline = time.monotonic() + 60.0
    while time.monotonic() < deadline:
        s, _, body = _http_request(f"{base_url}/api/v1/jobs/{job_id}", headers=headers)
        assert s == 200 and body is not None
        if body["status"] in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
            return body
        time.sleep(0.1)
    raise AssertionError(f"Job {job_id} did not finish in time")


def test_full_self_healing_browser_lifecycle_approve_and_replay_rejection(tmp_path: Path) -> None:
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "heal.db", artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_fixture_8765("v1") as fix_app, _run_api_server(app) as base_url:
        token, csrf = _bootstrap_session(base_url, codes[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        # Import recording
        s_imp, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_h,
            json_body={"session": rec},
        )
        assert s_imp == 201

        # Execute V1 -> ACTIONS_COMPLETED
        s_r1, _, j1 = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_r1 == 202 and j1 is not None
        j1_done = _poll_job(base_url, j1["job_id"], auth_h)
        assert j1_done["status"] == "COMPLETED"

        # Switch controlled fixture to V2
        fix_app.state.force_variant = "v2"

        # Execute original V1 against V2 -> FAILED / LOCATOR_NOT_FOUND
        s_r2, _, j2 = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_r2 == 202 and j2 is not None
        j2_done = _poll_job(base_url, j2["job_id"], auth_h)
        assert j2_done["status"] == "FAILED"
        failed_run_id = j2_done["run_id"]
        assert failed_run_id is not None

        _, _, rd_fail = _http_request(f"{base_url}/api/v1/runs/{failed_run_id}", headers=auth_h)
        assert rd_fail is not None and rd_fail["failure_code"] == "LOCATOR_NOT_FOUND"

        # Generate repair proposal (201)
        s_prop, _, prop_b = _http_request(
            f"{base_url}/api/v1/runs/{failed_run_id}/repair-proposals",
            method="POST",
            headers=mut_h,
        )
        assert s_prop == 201 and prop_b is not None
        prop_id = prop_b["proposal_id"]
        assert prop_b["original_locator"] == "#export-csv"
        assert prop_b["proposed_locator"] == "#download-report"
        assert prop_b["score"] == 100
        assert prop_b["lifecycle_status"] == "AWAITING_APPROVAL"

        # Pending proposal cannot be executed before APPROVE (403)
        s_pend, _, _ = _http_request(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": "appr-fake", "confirm_execution": True},
        )
        assert s_pend == 403

        # List & Detail retrieval
        s_list, _, list_b = _http_request(f"{base_url}/api/v1/repair-proposals", headers=auth_h)
        assert s_list == 200 and list_b is not None and list_b["total"] == 1
        s_det, _, det_b = _http_request(f"{base_url}/api/v1/repair-proposals/{prop_id}", headers=auth_h)
        assert s_det == 200 and det_b is not None and det_b["proposal_id"] == prop_id

        # Explicit APPROVE (does not expose nonce and does not auto-execute)
        s_dec, _, dec_b = _http_request(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/decision",
            method="POST",
            headers=mut_h,
            json_body={"decision": "APPROVE"},
        )
        assert s_dec == 200 and dec_b is not None
        assert dec_b["decision"] == "APPROVE"
        assert dec_b["lifecycle_status"] == "APPROVED"
        assert "nonce" not in json.dumps(dec_b)
        approval_id = dec_b["approval_id"]

        # Explicit repaired execution (202)
        s_exec, _, exec_b = _http_request(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": approval_id, "confirm_execution": True},
        )
        assert s_exec == 202 and exec_b is not None
        j3_done = _poll_job(base_url, exec_b["job_id"], auth_h)
        assert j3_done["status"] == "COMPLETED"
        repaired_run_id = j3_done["run_id"]
        assert repaired_run_id is not None

        _, _, rd_rep = _http_request(f"{base_url}/api/v1/runs/{repaired_run_id}", headers=auth_h)
        assert rd_rep is not None
        assert rd_rep["status"] == "ACTIONS_COMPLETED"
        assert rd_rep["workflow_version"] == 2
        assert len(rd_rep["artifacts"]) == 1

        # Active revision remains v1 (no automatic promotion)
        _, _, wf_det = _http_request(f"{base_url}/api/v1/workflows/w01-report-download", headers=auth_h)
        assert wf_det is not None and wf_det["active_revision_id"] == "w01-report-download:v1"

        # Approval replay rejected (409 APPROVAL_REUSED)
        s_rep, _, _ = _http_request(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": approval_id, "confirm_execution": True},
        )
        assert s_rep == 409


def test_deny_security_controls_and_invalid_repair_requests(tmp_path: Path) -> None:
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "deny.db", artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_fixture_8765("v2"), _run_api_server(app) as base_url:
        # Unauthenticated rejections
        for method, path in (
            ("POST", "/api/v1/runs/run-x/repair-proposals"),
            ("GET", "/api/v1/repair-proposals"),
            ("GET", "/api/v1/repair-proposals/prop-x"),
            ("POST", "/api/v1/repair-proposals/prop-x/decision"),
            ("POST", "/api/v1/repair-proposals/prop-x/runs"),
        ):
            s, _, _ = _http_request(
                f"{base_url}{path}",
                method=method,
                json_body={"decision": "APPROVE"} if "decision" in path else ({"approval_id": "appr-x"} if method == "POST" and path.endswith("/runs") else None),
            )
            assert s == 401

        token, csrf = _bootstrap_session(base_url, codes[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_h,
            json_body={"session": rec},
        )
        _, _, j_fail = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert j_fail is not None
        j_done = _poll_job(base_url, j_fail["job_id"], auth_h)
        failed_run_id = j_done["run_id"]
        assert failed_run_id is not None

        # Missing CSRF rejected
        s_nocsrf, _, _ = _http_request(
            f"{base_url}/api/v1/runs/{failed_run_id}/repair-proposals",
            method="POST",
            headers=auth_h,
        )
        assert s_nocsrf == 403

        # Untrusted Origin rejected
        s_orig, _, _ = _http_request(
            f"{base_url}/api/v1/repair-proposals",
            headers={"X-Manorax-Token": token, "Origin": "http://evil.com"},
        )
        assert s_orig == 403

        s_prop, _, prop_b = _http_request(
            f"{base_url}/api/v1/runs/{failed_run_id}/repair-proposals",
            method="POST",
            headers=mut_h,
        )
        assert s_prop == 201 and prop_b is not None
        prop_id = prop_b["proposal_id"]

        # Invalid decision rejected
        s_bad_dec, _, _ = _http_request(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/decision",
            method="POST",
            headers=mut_h,
            json_body={"decision": "AUTO_APPROVE"},
        )
        assert s_bad_dec == 422

        # Explicit DENY
        s_deny, _, deny_b = _http_request(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/decision",
            method="POST",
            headers=mut_h,
            json_body={"decision": "DENY"},
        )
        assert s_deny == 200 and deny_b is not None and deny_b["lifecycle_status"] == "DENIED"

        # Execution after DENY rejected (403 APPROVAL_DENIED)
        s_exec_deny, _, _ = _http_request(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": deny_b["approval_id"], "confirm_execution": True},
        )
        assert s_exec_deny == 403
