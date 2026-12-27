"""Targeted functional acceptance tests for TEST-002 (FR-007, FR-009, FR-010, FR-011)."""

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
def _run_fixture_server(default_variant: str = "v2") -> Iterator[Any]:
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
        raise RuntimeError("Fixture server failed to start on port 8765")

    try:
        yield app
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


def _http_req(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    json_body: Any = None,
) -> tuple[int, bytes]:
    data = None if json_body is None else json.dumps(json_body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method=method)
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=15.0) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def _bootstrap(base_url: str, code: str) -> tuple[str, str]:
    status, raw = _http_req(
        f"{base_url}/api/v1/auth/bootstrap",
        method="POST",
        headers={"Content-Type": "application/json"},
        json_body={"bootstrap_code": code},
    )
    assert status == 200
    body = json.loads(raw.decode("utf-8"))
    return body["session_token"], body["csrf_token"]


def _poll_job(base_url: str, job_id: str, headers: dict[str, str]) -> dict[str, Any]:
    deadline = time.monotonic() + 30.0
    while time.monotonic() < deadline:
        s, raw = _http_req(f"{base_url}/api/v1/jobs/{job_id}", headers=headers)
        assert s == 200
        job = json.loads(raw.decode("utf-8"))
        if job["status"] in {"COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT", "OUTCOME_UNKNOWN"}:
            return job
        time.sleep(0.1)
    raise AssertionError(f"Job {job_id} did not reach terminal state")


def test_promoted_reuse_fresh_verification_and_post_rollback_run_binding(tmp_path: Path) -> None:
    """Verify Option B fresh verification, immutable history on rollback, and post-rollback run binding."""
    db_path = tmp_path / "acceptance.db"
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=db_path, artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    recording = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_fixture_server("v2") as fix_app, _run_api_server(app) as base_url:
        token, csrf = _bootstrap(base_url, codes[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf, "Content-Type": "application/json"}

        s_imp, _ = _http_req(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_h,
            json_body={"session": recording},
        )
        assert s_imp == 201

        # V2 failure -> repair proposal -> APPROVE -> repaired run -> verify -> promote
        s_r1, r1_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={"revision_id": "w01-report-download:v1"},
        )
        assert s_r1 == 202
        j1_done = _poll_job(base_url, json.loads(r1_raw.decode("utf-8"))["job_id"], auth_h)
        assert j1_done["status"] == "FAILED"
        failed_run_id = j1_done["run_id"]

        s_prop, prop_raw = _http_req(
            f"{base_url}/api/v1/runs/{failed_run_id}/repair-proposals",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_prop == 201
        proposal_id = json.loads(prop_raw.decode("utf-8"))["proposal_id"]

        s_app, app_raw = _http_req(
            f"{base_url}/api/v1/repair-proposals/{proposal_id}/decision",
            method="POST",
            headers=mut_h,
            json_body={"decision": "APPROVE"},
        )
        assert s_app == 200
        approval_id = json.loads(app_raw.decode("utf-8"))["approval_id"]

        s_rep, rep_raw = _http_req(
            f"{base_url}/api/v1/repair-proposals/{proposal_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": approval_id},
        )
        assert s_rep == 202
        j2_done = _poll_job(base_url, json.loads(rep_raw.decode("utf-8"))["job_id"], auth_h)
        assert j2_done["status"] == "COMPLETED"
        repaired_run_id = j2_done["run_id"]

        s_v2, v2_raw = _http_req(
            f"{base_url}/api/v1/runs/{repaired_run_id}/verify",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_v2 == 201
        v2_body = json.loads(v2_raw.decode("utf-8"))
        assert v2_body["status"] == "VERIFIED"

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
        assert s_prom == 200
        prom_body = json.loads(prom_raw.decode("utf-8"))
        assert prom_body["revision_id"] == "w01-report-download:v2"
        assert prom_body["lifecycle_status"] == "PROMOTED"

        # Option B promoted reuse + independent fresh verification (FR-007, FR-009)
        s_opt, opt_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_opt == 202
        j3_done = _poll_job(base_url, json.loads(opt_raw.decode("utf-8"))["job_id"], auth_h)
        assert j3_done["status"] == "COMPLETED"
        opt_run_id = j3_done["run_id"]

        s_opt_run, opt_run_raw = _http_req(f"{base_url}/api/v1/runs/{opt_run_id}", headers=auth_h)
        assert s_opt_run == 200
        assert json.loads(opt_run_raw.decode("utf-8"))["revision_id"] == "w01-report-download:v2"

        s_v_opt, v_opt_raw = _http_req(
            f"{base_url}/api/v1/runs/{opt_run_id}/verify",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_v_opt == 201 and json.loads(v_opt_raw.decode("utf-8"))["status"] == "VERIFIED"

        # Rollback to v1 -> v2 remains preserved unmodified (FR-010)
        s_rb, rb_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/rollback",
            method="POST",
            headers=mut_h,
            json_body={
                "target_revision_id": "w01-report-download:v1",
                "expected_active_revision_id": "w01-report-download:v2",
                "reason": "Acceptance rollback verification",
                "confirm_rollback": True,
            },
        )
        assert s_rb == 200 and json.loads(rb_raw.decode("utf-8"))["revision_id"] == "w01-report-download:v1"

        s_v2_hist, v2_hist_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/revisions/w01-report-download:v2",
            headers=auth_h,
        )
        assert s_v2_hist == 200
        assert json.loads(v2_hist_raw.decode("utf-8"))["revision_id"] == "w01-report-download:v2"

        # Subsequent run after rollback binds to restored v1 and verifies on V1 (FR-010)
        fix_app.state.force_variant = "v1"
        s_post_rb, post_rb_raw = _http_req(
            f"{base_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_post_rb == 202
        j4_done = _poll_job(base_url, json.loads(post_rb_raw.decode("utf-8"))["job_id"], auth_h)
        assert j4_done["status"] == "COMPLETED"
        post_rb_run_id = j4_done["run_id"]

        s_pr_det, pr_det_raw = _http_req(f"{base_url}/api/v1/runs/{post_rb_run_id}", headers=auth_h)
        assert s_pr_det == 200
        assert json.loads(pr_det_raw.decode("utf-8"))["revision_id"] == "w01-report-download:v1"

        s_v_pr, v_pr_raw = _http_req(
            f"{base_url}/api/v1/runs/{post_rb_run_id}/verify",
            method="POST",
            headers=mut_h,
            json_body={},
        )
        assert s_v_pr == 201 and json.loads(v_pr_raw.decode("utf-8"))["status"] == "VERIFIED"

        # Audit trail records promotion, rollback, and verifications (FR-011)
        s_aud, aud_raw = _http_req(
            f"{base_url}/api/v1/audit?workflow_id=w01-report-download&limit=50",
            headers=auth_h,
        )
        assert s_aud == 200
        event_types = [item["event_type"] for item in json.loads(aud_raw.decode("utf-8"))["items"]]
        assert "REVISION_PROMOTED" in event_types
        assert "REVISION_ROLLED_BACK" in event_types
        assert "VERIFICATION_COMPLETED" in event_types
