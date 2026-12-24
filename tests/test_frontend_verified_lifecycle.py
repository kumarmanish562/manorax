"""Real-browser Playwright integration test for the complete BUILD-011 verified self-healing lifecycle."""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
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
FRONTEND_DIR = REPO_ROOT / "frontend"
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


@contextmanager
def _run_fixture_8765(default_variant: str = "v1") -> Iterator[Any]:
    if not _wait_port_free(8765):
        pytest.skip("Port 8765 is already in use; skipping live verified lifecycle test.")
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
    _wait_http_ok("http://127.0.0.1:8765/health", timeout=10.0)
    try:
        yield app
    finally:
        server.should_exit = True
        server.force_exit = True
        for srv in getattr(server, "servers", []):
            srv.close()
        thread.join(timeout=5.0)


@contextmanager
def _run_api_and_vite(tmp_dir: Path) -> Iterator[tuple[str, Path, str]]:
    if not (FRONTEND_DIR / "node_modules").exists():
        pytest.skip("frontend/node_modules not installed.")
    api_port = _free_port()
    vite_port = _free_port()
    vite_url = f"http://127.0.0.1:{vite_port}"

    db_path = (tmp_dir / "manorax_b11.db").as_posix()
    artifacts_dir = tmp_dir / "artifacts"
    api_out = tmp_dir / "api_stdout.log"
    api_err = tmp_dir / "api_err.log"

    api_proc: subprocess.Popen[str] | None = None
    vite_proc: subprocess.Popen[str] | None = None
    try:
        serve_code = (
            "from pathlib import Path; import uvicorn; "
            "from manorax.api.app import create_app; from manorax.api.config import AppConfig; "
            + f"uvicorn.run(create_app(AppConfig(db_path=Path({db_path!r}), artifacts_dir=Path({artifacts_dir.as_posix()!r}), "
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
        yield match.group(1), artifacts_dir, vite_url
    finally:
        _terminate_tree(vite_proc)
        _terminate_tree(api_proc)


def test_real_browser_complete_verified_promotion_option_b_artifact_audit_and_rollback() -> None:
    tmp_dir = Path(tempfile.mkdtemp(prefix="manorax_b011_"))
    try:
        with _run_fixture_8765("v1") as fixture_app, _run_api_and_vite(tmp_dir) as (bootstrap_code, artifacts_dir, vite_url):
            console_errors: list[str] = []
            with sync_playwright() as pw:
                browser = pw.chromium.launch(headless=True)
                context = browser.new_context(viewport={"width": 1280, "height": 800}, accept_downloads=True)
                page = context.new_page()
                page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

                try:
                    # 1. Authenticate & import W-01
                    page.goto(f"{vite_url}/", wait_until="networkidle")
                    page.wait_for_url("**/login")
                    page.get_by_label("Owner Bootstrap Code").fill(bootstrap_code)
                    page.get_by_role("button", name="Authenticate Local Session").click()
                    page.get_by_role("heading", name="Control Center").wait_for(timeout=10000)

                    page.get_by_role("button", name="Import recording").first.click()
                    page.get_by_label("Choose recording JSON file").set_input_files(str(RECORDER_FIXTURE))
                    page.get_by_role("button", name="Import workflow").click()
                    page.wait_for_url("**/workflows/w01-report-download", timeout=10000)

                    # 2. Execute V1 & independently verify
                    page.get_by_role("button", name="Execute active revision").click()
                    page.get_by_role("button", name="Confirm execution").click()
                    page.get_by_text("COMPLETED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)
                    page.get_by_text("Not verified yet").wait_for(timeout=5000)
                    page.get_by_role("button", name="Verify outcome").click()
                    page.get_by_text("VERIFIED", exact=True).wait_for(timeout=5000)

                    # 3. Switch fixture to V2, fail, generate proposal, approve, execute repaired
                    fixture_app.state.force_variant = "v2"
                    page.goto(f"{vite_url}/workflows/w01-report-download", wait_until="networkidle")
                    page.get_by_role("button", name="Execute active revision").click()
                    page.get_by_role("button", name="Confirm execution").click()
                    page.get_by_text("FAILED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)
                    page.get_by_role("button", name="Generate repair proposal").click()
                    page.wait_for_url("**/repairs/*", timeout=10000)

                    page.get_by_role("button", name="Approve repair").click()
                    page.get_by_role("button", name="Confirm approval").click()
                    page.get_by_text(re.compile(r"Repair approved")).wait_for(timeout=5000)

                    page.get_by_role("button", name="Execute approved repair").click()
                    page.get_by_role("button", name="Confirm repaired execution").click()
                    page.get_by_text("COMPLETED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)

                    # 4. Independently verify repaired run, then promote v2
                    page.get_by_text("Not verified yet").wait_for(timeout=5000)
                    page.get_by_role("button", name="Verify outcome").click()
                    page.get_by_text("VERIFIED", exact=True).wait_for(timeout=5000)
                    page.get_by_role("link", name="Review promotion").click()
                    page.wait_for_url("**/workflows/w01-report-download", timeout=5000)

                    page.get_by_role("button", name="Promote candidate").click()
                    page.get_by_role("button", name="Confirm promotion").click()
                    page.get_by_text("Promoted w01-report-download:v2 as the active revision.").wait_for(timeout=5000)
                    page.get_by_text("w01-report-download:v2 (v2)").wait_for(timeout=5000)

                    # 5. Execute active promoted revision (Option B) without new repair approval
                    page.get_by_role("button", name="Execute active revision").click()
                    page.get_by_role("button", name="Confirm execution").click()
                    page.get_by_text("COMPLETED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)
                    promoted_run_id = page.url.rsplit("/", 1)[-1]

                    # Fresh verification of promoted run
                    page.get_by_text("Not verified yet").wait_for(timeout=5000)
                    page.get_by_role("button", name="Verify outcome").click()
                    page.get_by_text("VERIFIED", exact=True).wait_for(timeout=5000)

                    # 6. Secure artifact download & SHA-256 comparison
                    with page.expect_download() as dl_info:
                        page.get_by_role("button", name="Download artifact").click()
                    download = dl_info.value
                    dl_path = tmp_dir / "downloaded.csv"
                    download.save_as(str(dl_path))
                    expected_bytes = (artifacts_dir / promoted_run_id / "sales-2026-11.csv").read_bytes()
                    assert hashlib.sha256(dl_path.read_bytes()).hexdigest() == hashlib.sha256(expected_bytes).hexdigest()

                    # 7. Audit history verification
                    page.get_by_role("link", name="Audit History", exact=True).click()
                    page.wait_for_url("**/audit", timeout=5000)
                    page.get_by_text("REVISION_PROMOTED").first.wait_for(timeout=5000)

                    # 8. Rollback to v1 & verify stale v1/Option B checks
                    page.goto(f"{vite_url}/workflows/w01-report-download", wait_until="networkidle")
                    page.get_by_role("tab", name=re.compile(r"Revision history")).click()
                    page.get_by_role("button", name="Roll back to this").click()
                    page.get_by_role("button", name="Confirm rollback").click()
                    page.get_by_text("Rolled back active revision to w01-report-download:v1.").wait_for(timeout=5000)

                    # 9. Reload recovery, zero persistent credentials, logout
                    page.reload(wait_until="networkidle")
                    page.get_by_text("w01-report-download:v1 (v1)").wait_for(timeout=5000)
                    assert page.evaluate("() => window.localStorage.length") == 0
                    assert page.evaluate("() => window.sessionStorage.length") == 0

                    page.get_by_role("button", name="Logout").click()
                    page.wait_for_url("**/login", timeout=5000)

                    unexpected_errors = [e for e in console_errors if "401" not in e and "404" not in e]
                    assert unexpected_errors == []
                finally:
                    context.close()
                    browser.close()
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
