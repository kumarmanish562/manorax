"""BUILD-012 end-to-end extension-to-workflow integration, EXEC-UI-R01, and REV-R01 tests."""

from __future__ import annotations

import hashlib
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


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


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
    api_port = _free_port()
    db_path = (tmp_dir / "b12.db").as_posix()
    art_dir = (tmp_dir / "artifacts").as_posix()
    api_out = tmp_dir / "api_out.log"
    api_err = tmp_dir / "api_err.log"
    serve_code = (
        "from pathlib import Path; import uvicorn; "
        "from manorax.api.app import create_app; from manorax.api.config import AppConfig; "
        + f"uvicorn.run(create_app(AppConfig(db_path=Path({db_path!r}), artifacts_dir=Path({art_dir!r}))), "
        + f"host='127.0.0.1', port={api_port}, log_level='warning')"
    )
    proc: subprocess.Popen[str] | None = None
    try:
        with open(api_out, "w", encoding="utf-8") as f_out, open(api_err, "w", encoding="utf-8") as f_err:
            proc = subprocess.Popen(
                [sys.executable, "-u", "-c", serve_code],
                stdout=f_out,
                stderr=f_err,
                cwd=str(REPO_ROOT),
            )
        base_url = f"http://127.0.0.1:{api_port}"
        deadline = time.monotonic() + 20.0
        while time.monotonic() < deadline:
            try:
                with urllib.request.urlopen(f"{base_url}/api/v1/health", timeout=1.0) as r:
                    if r.status == 200:
                        break
            except Exception:
                time.sleep(0.1)
        m = None
        while time.monotonic() < deadline:
            m = re.search(
                r"One-time bootstrap code \(expires in \d+s\): (\S+)",
                api_out.read_text(encoding="utf-8"),
            )
            if m is not None:
                break
            time.sleep(0.1)
        assert m, f"Bootstrap code not found; stderr={api_err.read_text(encoding='utf-8')}"
        yield base_url, m.group(1)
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
        with urllib.request.urlopen(req, timeout=30.0) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def _http_bytes(
    url: str,
    *,
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, str], bytes]:
    req = urllib.request.Request(url, method="GET")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, resp_headers, resp.read()
    except urllib.error.HTTPError as exc:
        resp_headers = {k.lower(): v for k, v in exc.headers.items()}
        return exc.code, resp_headers, exc.read()


def _poll_job(api_url: str, job_id: str, headers: dict[str, str]) -> dict[str, Any]:
    deadline = time.monotonic() + 60.0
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


def test_real_extension_recording_complete_verified_self_healing_lifecycle(tmp_path: Path) -> None:
    """REC-R02: Continuous real Chrome MV3 recording -> verified V1 -> V2 heal -> Option B -> rollback -> verified V1."""
    profile_dir = tmp_path / "ext-profile-rec-r02"
    profile_dir.mkdir(parents=True, exist_ok=True)

    with _run_fixture_8765("v1") as fix_app, _run_api_server(tmp_path) as (api_url, bootstrap_code):
        # 1. Record and export real W-01 session using unpacked Chrome MV3 extension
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
                exported_bytes = exported_file.read_bytes()
                export_sha256 = hashlib.sha256(exported_bytes).hexdigest()
                assert len(export_sha256) == 64
                session_payload = json.loads(exported_bytes.decode("utf-8"))
                assert session_payload["schema_version"] == "0.1.0"
                assert session_payload["status"] == "stopped"
                assert session_payload["event_count"] == 4
            finally:
                context.close()

        # 2. Authenticate and import actual exported recording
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
        wf_id = imp_data["workflow_id"]
        orig_rev_id = imp_data["active_revision_id"]
        assert imp_data["metadata"]["input_classification"] == "recorder_export"

        # 3. Execute original workflow on V1 and independently verify VERIFIED
        s_run1, job1 = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/runs",
            method="POST",
            body={"revision_id": orig_rev_id},
            headers=headers,
        )
        assert s_run1 == 202
        job1_done = _poll_job(api_url, job1["job_id"], headers)
        assert job1_done["status"] == "COMPLETED"
        orig_run_id = job1_done["run_id"]

        s_ver1, ver1 = _http_json(
            f"{api_url}/api/v1/runs/{orig_run_id}/verify",
            method="POST",
            headers=headers,
        )
        assert s_ver1 == 201 and ver1["status"] == "VERIFIED"
        orig_ver_id = ver1["verification_id"]

        # 4. Switch fixture to V2 -> execute original revision -> LOCATOR_NOT_FOUND
        fix_app.state.force_variant = "v2"
        s_run2, job2 = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/runs",
            method="POST",
            body={"revision_id": orig_rev_id},
            headers=headers,
        )
        assert s_run2 == 202
        job2_done = _poll_job(api_url, job2["job_id"], headers)
        assert job2_done["status"] == "FAILED"
        fail_run_id = job2_done["run_id"]

        s_fail_det, fail_det = _http_json(f"{api_url}/api/v1/runs/{fail_run_id}", headers=headers)
        assert s_fail_det == 200
        assert fail_det["failure_code"] == "LOCATOR_NOT_FOUND"
        assert fail_det["repair_eligible"] is True

        # 5. Generate repair proposal and explicitly APPROVE without auto-execution
        s_prop, prop = _http_json(
            f"{api_url}/api/v1/runs/{fail_run_id}/repair-proposals",
            method="POST",
            headers=headers,
        )
        assert s_prop == 201
        proposal_id = prop["proposal_id"]
        cand_rev_id = prop["candidate_revision_id"]
        assert prop["original_locator"] == "#export-csv"
        assert prop["proposed_locator"] == "#download-report"

        s_dec, appr = _http_json(
            f"{api_url}/api/v1/repair-proposals/{proposal_id}/decision",
            method="POST",
            body={"decision": "APPROVE"},
            headers=headers,
        )
        assert s_dec == 200
        approval_id = appr["approval_id"]

        s_wf_pre, wf_pre = _http_json(f"{api_url}/api/v1/workflows/{wf_id}", headers=headers)
        assert s_wf_pre == 200 and wf_pre["active_revision_id"] == orig_rev_id

        # 6. Separate authorized repaired execution + approval replay rejection + independent verification
        s_rep, job_rep = _http_json(
            f"{api_url}/api/v1/repair-proposals/{proposal_id}/runs",
            method="POST",
            body={"approval_id": approval_id, "confirm_execution": True},
            headers=headers,
        )
        assert s_rep == 202
        rep_done = _poll_job(api_url, job_rep["job_id"], headers)
        assert rep_done["status"] == "COMPLETED"
        rep_run_id = rep_done["run_id"]

        s_replay, _ = _http_json(
            f"{api_url}/api/v1/repair-proposals/{proposal_id}/runs",
            method="POST",
            body={"approval_id": approval_id, "confirm_execution": True},
            headers=headers,
        )
        assert s_replay in {403, 409}

        s_ver2, ver2 = _http_json(
            f"{api_url}/api/v1/runs/{rep_run_id}/verify",
            method="POST",
            headers=headers,
        )
        assert s_ver2 == 201 and ver2["status"] == "VERIFIED"
        assert ver2["promotion_eligible"] is True
        rep_ver_id = ver2["verification_id"]
        assert rep_ver_id != orig_ver_id

        # 7. Reject wrong verification promotion, then explicitly promote verified candidate
        s_bad_prom, _ = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/promote",
            method="POST",
            body={
                "candidate_revision_id": cand_rev_id,
                "verification_id": orig_ver_id,
                "expected_active_revision_id": orig_rev_id,
                "confirm_promotion": True,
            },
            headers=headers,
        )
        assert s_bad_prom == 409

        s_prom, prom = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/promote",
            method="POST",
            body={
                "candidate_revision_id": cand_rev_id,
                "verification_id": rep_ver_id,
                "expected_active_revision_id": orig_rev_id,
                "confirm_promotion": True,
            },
            headers=headers,
        )
        assert s_prom == 200 and prom["lifecycle_status"] == "PROMOTED"

        # 8. Option B promoted reuse + confirm no inherited VERIFIED + fresh verification
        s_opt, job_opt = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/runs",
            method="POST",
            body={"revision_id": cand_rev_id},
            headers=headers,
        )
        assert s_opt == 202
        opt_done = _poll_job(api_url, job_opt["job_id"], headers)
        assert opt_done["status"] == "COMPLETED"
        opt_run_id = opt_done["run_id"]

        s_no_ver, _ = _http_json(f"{api_url}/api/v1/runs/{opt_run_id}/verification", headers=headers)
        assert s_no_ver == 404

        s_ver3, ver3 = _http_json(
            f"{api_url}/api/v1/runs/{opt_run_id}/verify",
            method="POST",
            headers=headers,
        )
        assert s_ver3 == 201 and ver3["status"] == "VERIFIED"
        opt_ver_id = ver3["verification_id"]
        assert opt_ver_id not in {orig_ver_id, rep_ver_id}

        # 9. Download authenticated artifact and verify SHA-256 & CSV contents
        s_arts, arts = _http_json(f"{api_url}/api/v1/runs/{opt_run_id}/artifacts", headers=headers)
        assert s_arts == 200 and arts["total"] >= 1
        report_art = next(item for item in arts["items"] if item["artifact_id"] == "report")
        s_dl, dl_headers, dl_bytes = _http_bytes(
            f"{api_url}/api/v1/runs/{opt_run_id}/artifacts/report",
            headers={"X-Manorax-Token": boot_data["session_token"]},
        )
        assert s_dl == 200
        assert dl_headers.get("content-type", "").startswith("text/csv")
        assert len(dl_bytes) <= 1_048_576
        assert hashlib.sha256(dl_bytes).hexdigest() == report_art["sha256"]
        dl_text = dl_bytes.decode("utf-8")
        assert "2026-11" in dl_text and "sales" in dl_text

        # 10. Audit trail check
        s_aud, aud = _http_json(f"{api_url}/api/v1/audit?workflow_id={wf_id}&limit=100", headers=headers)
        assert s_aud == 200
        aud_types = {ev["event_type"] for ev in aud["items"]}
        for expected_event in (
            "WORKFLOW_CREATED",
            "VERIFICATION_COMPLETED",
            "REVISION_PROMOTED",
            "PROMOTED_AUTHORIZATION_ISSUED",
            "PROMOTED_AUTHORIZATION_CONSUMED",
        ):
            assert expected_event in aud_types

        # 11. Rollback requires mandatory expected_active_revision_id; valid rollback restores orig_rev_id
        s_rb_omit, _ = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/rollback",
            method="POST",
            body={"target_revision_id": orig_rev_id, "reason": "Omit check", "confirm_rollback": True},
            headers=headers,
        )
        assert s_rb_omit == 422

        s_rb, rb = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/rollback",
            method="POST",
            body={
                "target_revision_id": orig_rev_id,
                "expected_active_revision_id": cand_rev_id,
                "reason": "TEST-004 E2E rollback",
                "confirm_rollback": True,
            },
            headers=headers,
        )
        assert s_rb == 200 and rb["revision_id"] == orig_rev_id

        s_stale_cand, _ = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/runs",
            method="POST",
            body={"revision_id": cand_rev_id},
            headers=headers,
        )
        assert s_stale_cand == 403

        # 12. Restore V1 fixture, execute restored original revision, and verify VERIFIED
        fix_app.state.force_variant = "v1"
        s_rest, job_rest = _http_json(
            f"{api_url}/api/v1/workflows/{wf_id}/runs",
            method="POST",
            body={"revision_id": orig_rev_id},
            headers=headers,
        )
        assert s_rest == 202
        rest_done = _poll_job(api_url, job_rest["job_id"], headers)
        assert rest_done["status"] == "COMPLETED"
        rest_run_id = rest_done["run_id"]

        s_ver4, ver4 = _http_json(
            f"{api_url}/api/v1/runs/{rest_run_id}/verify",
            method="POST",
            headers=headers,
        )
        assert s_ver4 == 201 and ver4["status"] == "VERIFIED"
        assert ver4["verification_id"] not in {orig_ver_id, rep_ver_id, opt_ver_id}

        # 13. Logout invalidates session
        s_lo, _ = _http_json(f"{api_url}/api/v1/auth/logout", method="POST", headers=headers)
        assert s_lo == 200
        s_post_lo, _ = _http_json(f"{api_url}/api/v1/workflows", headers=headers)
        assert s_post_lo == 401
