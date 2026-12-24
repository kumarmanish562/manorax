"""Real-browser Playwright integration test for BUILD-009 dashboard, import, and workflow UI."""

from __future__ import annotations

import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = REPO_ROOT / "frontend"
RECORDER_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "recorder-session-v1.json"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _port_in_use(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


def _wait_http_ok(url: str, timeout: float = 20.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=1.0) as resp:
                if resp.status == 200:
                    return
        except Exception:
            time.sleep(0.15)
    raise RuntimeError(f"Service did not become ready at {url}")


def _terminate_tree(proc: subprocess.Popen[str] | None) -> None:
    if proc is None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    else:
        proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()


def _wait_port_free(port: int, timeout: float = 15.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if not _port_in_use(port):
            return True
        time.sleep(0.1)
    return not _port_in_use(port)


def test_real_browser_dashboard_import_and_workflow_inspection() -> None:
    if not (FRONTEND_DIR / "node_modules").exists():
        pytest.skip("frontend/node_modules not installed.")
    api_port = _free_port()
    vite_port = _free_port()
    vite_url = f"http://127.0.0.1:{vite_port}"

    tmp_dir = Path(tempfile.mkdtemp(prefix="manorax_b009_"))
    db_path = (tmp_dir / "manorax_test.db").as_posix()
    artifacts_dir = (tmp_dir / "artifacts").as_posix()
    api_out = tmp_dir / "api_stdout.log"
    api_err = tmp_dir / "api_err.log"
    invalid_json_path = tmp_dir / "invalid.json"
    invalid_json_path.write_text(
        '{"schema_version": "0.1.0", "session_id": "invalid-session-001", "status": "recording"}',
        encoding="utf-8",
    )

    api_proc: subprocess.Popen[str] | None = None
    vite_proc: subprocess.Popen[str] | None = None
    try:
        serve_code = (
            "from pathlib import Path; import uvicorn; "
            "from manorax.api.app import create_app; from manorax.api.config import AppConfig; "
            + f"uvicorn.run(create_app(AppConfig(db_path=Path({db_path!r}), artifacts_dir=Path({artifacts_dir!r}), "
            + f"trusted_origins=('http://127.0.0.1:{api_port}', 'http://127.0.0.1:{vite_port}'))), "
            + f"host='127.0.0.1', port={api_port}, log_level='warning')"
        )
        with open(api_out, "w", encoding="utf-8") as f_out, open(api_err, "w", encoding="utf-8") as f_err:
            api_proc = subprocess.Popen(
                [sys.executable, "-u", "-c", serve_code],
                stdout=f_out,
                stderr=f_err,
                cwd=str(REPO_ROOT),
            )
        _wait_http_ok(f"http://127.0.0.1:{api_port}/api/v1/health", timeout=45.0)

        vite_env = dict(os.environ)
        vite_env["MANORAX_VITE_PORT"] = str(vite_port)
        vite_env["MANORAX_API_TARGET"] = f"http://127.0.0.1:{api_port}"
        vite_proc = subprocess.Popen(
            ["node", str(FRONTEND_DIR / "node_modules" / "vite" / "bin" / "vite.js")],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            cwd=str(FRONTEND_DIR),
            env=vite_env,
            text=True,
        )
        _wait_http_ok(f"{vite_url}/", timeout=45.0)

        match = re.search(
            r"One-time bootstrap code \(expires in \d+s\): (\S+)",
            api_out.read_text(encoding="utf-8"),
        )
        assert match, "Bootstrap code not found in backend stdout"
        bootstrap_code = match.group(1)

        console_errors: list[str] = []
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 800})
            page = context.new_page()
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

            try:
                # 1. Unauthenticated redirect -> /login, authenticate via owner bootstrap
                page.goto(f"{vite_url}/", wait_until="networkidle")
                page.wait_for_url("**/login")
                page.get_by_label("Owner Bootstrap Code").fill(bootstrap_code)
                page.get_by_role("button", name="Authenticate Local Session").click()
                page.get_by_role("heading", name="Control Center").wait_for(timeout=10000)

                # 2. Initial empty state & honest Unavailable verified metric
                page.get_by_text("No workflows imported yet").wait_for(timeout=5000)
                page.get_by_text("Unavailable").wait_for(timeout=5000)

                # 3. Open import dialog, preview recorder fixture, and submit import
                page.get_by_role("button", name="Import recording").first.click()
                page.get_by_role("dialog").wait_for(timeout=5000)
                page.get_by_label("Choose recording JSON file").set_input_files(str(RECORDER_FIXTURE))
                page.get_by_text("Untrusted Client Preview").wait_for(timeout=5000)
                page.get_by_text("w01-demo-session-001").wait_for(timeout=5000)
                page.get_by_role("button", name="Import workflow").click()

                # 4. Navigated to workflow detail with persisted steps & revision
                page.wait_for_url("**/workflows/w01-report-download", timeout=10000)
                page.get_by_text("Workflow imported and initial revision persisted.").wait_for(timeout=5000)
                page.get_by_text("step-1").wait_for(timeout=5000)
                page.get_by_text("step-4").wait_for(timeout=5000)

                # 5. Inspect revision history and exact revision detail
                page.get_by_role("tab", name=re.compile(r"Revision history")).click()
                page.get_by_text("w01-report-download:v1").first.wait_for(timeout=5000)
                page.get_by_role("button", name="Inspect revision").click()
                page.get_by_text("Immutable revision v1").wait_for(timeout=5000)

                # 6. Navigate to workflow list & confirm persistence
                page.get_by_role("link", name="Workflows", exact=True).click()
                page.wait_for_url("**/workflows", timeout=5000)
                page.get_by_text("W-01 Report Download (Sales 2026-11)").wait_for(timeout=5000)

                # 7. Return to dashboard -> authoritative counts & refresh
                page.get_by_role("link", name="Dashboard", exact=True).click()
                page.wait_for_url(f"{vite_url}/", timeout=5000)
                page.get_by_text("W-01 Report Download (Sales 2026-11)").wait_for(timeout=5000)

                page.reload(wait_until="networkidle")
                page.get_by_text("W-01 Report Download (Sales 2026-11)").wait_for(timeout=10000)

                # 8. Re-import identical recording -> 200 duplicate notice, still 1 workflow
                page.get_by_role("button", name="Import recording").first.click()
                page.get_by_label("Choose recording JSON file").set_input_files(str(RECORDER_FIXTURE))
                page.get_by_role("button", name="Import workflow").click()
                page.wait_for_url("**/workflows/w01-report-download", timeout=10000)
                page.get_by_text("Identical recording already imported").wait_for(timeout=5000)

                # 9. Invalid recording rejection
                page.get_by_role("link", name="Workflows", exact=True).click()
                page.get_by_role("button", name="Import recording").first.click()
                page.get_by_label("Choose recording JSON file").set_input_files(str(invalid_json_path))
                page.get_by_text('Recording status must be "stopped" before import.').wait_for(timeout=5000)
                page.get_by_role("button", name="Cancel").click()

                # 10. Mobile viewport & zero persistent credentials
                page.set_viewport_size({"width": 390, "height": 844})
                page.get_by_role("button", name="Open navigation menu").wait_for(timeout=5000)
                assert page.evaluate("() => window.localStorage.length") == 0
                assert page.evaluate("() => window.sessionStorage.length") == 0

                # 11. Logout & verify session invalidated
                page.get_by_role("button", name="Logout").click()
                page.wait_for_url("**/login", timeout=5000)
                page.goto(f"{vite_url}/workflows", wait_until="networkidle")
                page.wait_for_url("**/login", timeout=5000)

                unexpected_errors = [e for e in console_errors if "401" not in e]
                assert unexpected_errors == []
            finally:
                context.close()
                browser.close()
    finally:
        _terminate_tree(vite_proc)
        _terminate_tree(api_proc)
        shutil.rmtree(tmp_dir, ignore_errors=True)
