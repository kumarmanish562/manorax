"""BUILD-012 end-to-end extension-to-workflow integration, EXEC-UI-R01, and REV-R01 tests."""

from __future__ import annotations

import json
import re
import socket
import subprocess
import sys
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
from playwright.sync_api import sync_playwright

from fixture.app import create_app as create_fixture_app

REPO_ROOT = Path(__file__).resolve().parent.parent
EXTENSION_DIR = REPO_ROOT / "extension"
RECORDER_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "recorder-session-v1.json"


def _port_in_use(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


def _wait_port_free(port: int, timeout: float = 20.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if not _port_in_use(port):
            return True
        time.sleep(0.1)
    return not _port_in_use(port)


@contextmanager
def _run_fixture_8765(default_variant: str = "v1") -> Iterator[Any]:
    if not _wait_port_free(8765):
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
            with urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=1.0) as r:
                if r.status == 200:
                    break
        except Exception:
            time.sleep(0.05)
    try:
        yield app
    finally:
        server.should_exit = True
        server.force_exit = True
        for srv in getattr(server, "servers", []):
            srv.close()
        thread.join(timeout=5.0)


@contextmanager
def _run_api_server(tmp_dir: Path) -> Iterator[tuple[str, str]]:
    if not _wait_port_free(8000):
        pytest.skip("Port 8000 is already in use.")
    db_path = (tmp_dir / "b12.db").as_posix()
    art_dir = (tmp_dir / "artifacts").as_posix()
    api_out = tmp_dir / "api_out.log"
    api_err = tmp_dir / "api_err.log"
    serve_code = (
        "from pathlib import Path; import uvicorn; "
        "from manorax.api.app import create_app; from manorax.api.config import AppConfig; "
        + f"uvicorn.run(create_app(AppConfig(db_path=Path({db_path!r}), artifacts_dir=Path({art_dir!r}))), "
        + "host='127.0.0.1', port=8000, log_level='warning')"
    )
    proc: subprocess.Popen[str] | None = None
    try:
        with open(api_out, "w", encoding="utf-8") as f_out, open(api_err, "w", encoding="utf-8") as f_err:
            proc = subprocess.Popen(
                [sys.executable, "-c", serve_code],
                stdout=f_out,
                stderr=f_err,
                cwd=str(REPO_ROOT),
            )
        deadline = time.monotonic() + 15.0
        while time.monotonic() < deadline:
            try:
                with urllib.request.urlopen("http://127.0.0.1:8000/api/v1/health", timeout=1.0) as r:
                    if r.status == 200:
                        break
            except Exception:
                time.sleep(0.1)
        m = re.search(
            r"One-time bootstrap code \(expires in \d+s\): (\S+)",
            api_out.read_text(encoding="utf-8"),
        )
        assert m
        yield "http://127.0.0.1:8000", m.group(1)
    finally:
        if proc is not None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()


def _http_json(
    url: str,
    *,
    method: str = "GET",
    body: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, Any]]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/json")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def _poll_job(api_url: str, job_id: str, headers: dict[str, str]) -> dict[str, Any]:
    deadline = time.monotonic() + 25.0
    while time.monotonic() < deadline:
        _, st = _http_json(f"{api_url}/api/v1/jobs/{job_id}", headers=headers)
        if st["status"] in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
            return st
        time.sleep(0.25)
    raise AssertionError(f"Job {job_id} did not reach terminal state")


def test_real_extension_record_export_import_and_execute(tmp_path: Path) -> None:
    """REC-R01: Record via real Chrome MV3 extension, export JSON, import into backend, and execute."""
    profile_dir = tmp_path / "ext-profile"
    profile_dir.mkdir(parents=True, exist_ok=True)

    with _run_fixture_8765("v1"), _run_api_server(tmp_path) as (api_url, bootstrap_code):
        with sync_playwright() as pw:
            context = pw.chromium.launch_persistent_context(
                str(profile_dir),
                channel="chromium",
                headless=True,
                accept_downloads=True,
                args=[
                    f"--disable-extensions-except={EXTENSION_DIR}",
                    f"--load-extension={EXTENSION_DIR}",
                ],
            )
            try:
                workers = context.service_workers
                if not workers:
                    workers = [context.wait_for_event("serviceworker", timeout=10000)]
                ext_id = workers[0].url.split("/")[2]

                report_page = context.new_page()
                report_page.goto("http://127.0.0.1:8765/reports?variant=v1", wait_until="networkidle")
                report_page.select_option("#report-period", "2026-12")
                report_page.select_option("#report-type", "inventory")

                popup_page = context.new_page()
                popup_page.goto(f"chrome-extension://{ext_id}/popup/popup.html", wait_until="domcontentloaded")
                popup_page.wait_for_timeout(200)

                report_page.bring_to_front()
                popup_page.evaluate(
                    """async () => {
                        const tabs = await chrome.tabs.query({ url: "http://127.0.0.1:8765/reports*" });
                        await chrome.tabs.update(tabs[0].id, { active: true });
                    }"""
                )
                popup_page.click("#start-btn")
                popup_page.wait_for_function(
                    "() => document.getElementById('status-badge').textContent === 'recording'"
                )

                report_page.select_option("#report-period", "2026-11")
                report_page.select_option("#report-type", "sales")
                with report_page.expect_download() as csv_dl:
                    report_page.click("#export-csv")
                _ = csv_dl.value

                popup_page.wait_for_function(
                    "() => document.getElementById('event-count').textContent === '4'"
                )
                popup_page.click("#stop-btn")
                popup_page.wait_for_function(
                    "() => document.getElementById('status-badge').textContent === 'stopped'"
                )

                with popup_page.expect_download() as json_dl:
                    popup_page.click("#export-btn")
                exported_file = tmp_path / json_dl.value.suggested_filename
                json_dl.value.save_as(str(exported_file))
                session_payload = json.loads(exported_file.read_text(encoding="utf-8"))
                assert session_payload["schema_version"] == "0.1.0"
                assert session_payload["status"] == "stopped"
                assert session_payload["event_count"] == 4
            finally:
                context.close()

        s_boot, boot_data = _http_json(
            f"{api_url}/api/v1/auth/bootstrap",
            method="POST",
            body={"bootstrap_code": bootstrap_code},
        )
        assert s_boot == 200
        headers = {
            "X-Manorax-Token": boot_data["session_token"],
            "X-CSRF-Token": boot_data["csrf_token"],
        }

        s_imp, imp_data = _http_json(
            f"{api_url}/api/v1/workflows/import",
            method="POST",
            body={"session": session_payload},
            headers=headers,
        )
        assert s_imp == 201
        assert imp_data["workflow_id"] == "w01-report-download"
        assert imp_data["metadata"]["input_classification"] == "recorder_export"

        s_run, job_data = _http_json(
            f"{api_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            body={"revision_id": imp_data["active_revision_id"]},
            headers=headers,
        )
        assert s_run == 202
        assert _poll_job(api_url, job_data["job_id"], headers)["status"] == "COMPLETED"


def test_stale_execution_revision_and_stale_rollback_rejected_atomically(tmp_path: Path) -> None:
    """EXEC-UI-R01 & REV-R01: Stale v1 execution and stale rollback rejected with 409 without browser launch."""
    session_data = json.loads(RECORDER_FIXTURE.read_text(encoding="utf-8"))

    with _run_fixture_8765("v2"), _run_api_server(tmp_path) as (api_url, bootstrap_code):
        s_boot, boot_data = _http_json(
            f"{api_url}/api/v1/auth/bootstrap",
            method="POST",
            body={"bootstrap_code": bootstrap_code},
        )
        assert s_boot == 200
        headers = {
            "X-Manorax-Token": boot_data["session_token"],
            "X-CSRF-Token": boot_data["csrf_token"],
        }

        assert _http_json(
            f"{api_url}/api/v1/workflows/import",
            method="POST",
            body={"session": session_data},
            headers=headers,
        )[0] == 201

        s_run, job_fail = _http_json(
            f"{api_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            body={"revision_id": "w01-report-download:v1"},
            headers=headers,
        )
        assert s_run == 202
        fail_job = _poll_job(api_url, job_fail["job_id"], headers)
        assert fail_job["status"] == "FAILED"

        s_prop, prop = _http_json(
            f"{api_url}/api/v1/runs/{fail_job['run_id']}/repair-proposals",
            method="POST",
            headers=headers,
        )
        assert s_prop == 201

        s_dec, appr = _http_json(
            f"{api_url}/api/v1/repair-proposals/{prop['proposal_id']}/decision",
            method="POST",
            body={"decision": "APPROVE"},
            headers=headers,
        )
        assert s_dec == 200

        s_rep, job_rep = _http_json(
            f"{api_url}/api/v1/repair-proposals/{prop['proposal_id']}/runs",
            method="POST",
            body={"approval_id": appr["approval_id"], "confirm_execution": True},
            headers=headers,
        )
        assert s_rep == 202
        rep_job = _poll_job(api_url, job_rep["job_id"], headers)
        assert rep_job["status"] == "COMPLETED"

        s_ver, ver = _http_json(
            f"{api_url}/api/v1/runs/{rep_job['run_id']}/verify",
            method="POST",
            headers=headers,
        )
        assert s_ver == 201
        assert ver["status"] == "VERIFIED"

        s_prom, _ = _http_json(
            f"{api_url}/api/v1/workflows/w01-report-download/promote",
            method="POST",
            body={
                "candidate_revision_id": "w01-report-download:v2",
                "verification_id": ver["verification_id"],
                "expected_active_revision_id": "w01-report-download:v1",
                "confirm_promotion": True,
            },
            headers=headers,
        )
        assert s_prom == 200

        # EXEC-UI-R01: Stale v1 execution rejected with 409
        s_exec, _ = _http_json(
            f"{api_url}/api/v1/workflows/w01-report-download/runs",
            method="POST",
            body={"revision_id": "w01-report-download:v1"},
            headers=headers,
        )
        assert s_exec == 409

        # REV-R01: Stale rollback (expecting v1 when v2 is active) rejected with 409
        s_rb, _ = _http_json(
            f"{api_url}/api/v1/workflows/w01-report-download/rollback",
            method="POST",
            body={
                "target_revision_id": "w01-report-download:v1",
                "reason": "Stale test",
                "expected_active_revision_id": "w01-report-download:v1",
                "confirm_rollback": True,
            },
            headers=headers,
        )
        assert s_rb == 409
