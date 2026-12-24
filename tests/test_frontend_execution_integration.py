"""Real-browser Playwright integration tests for BUILD-010 execution and self-healing UI."""

from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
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


@contextmanager
def _run_fixture_8765(default_variant: str = "v1") -> Iterator[Any]:
    if not _wait_port_free(8765):
        pytest.skip("Port 8765 is already in use; skipping live execution integration test.")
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

    db_path = (tmp_dir / "manorax_b10.db").as_posix()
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


def test_real_browser_execution_failure_approval_repaired_run_and_replay_rejection() -> None:
    tmp_dir = Path(tempfile.mkdtemp(prefix="manorax_b010_exec_"))
    try:
        with _run_fixture_8765("v1") as fixture_app, _run_api_and_vite(tmp_dir) as (bootstrap_code, artifacts_dir, vite_url):
            console_errors: list[str] = []
            with sync_playwright() as pw:
                browser = pw.chromium.launch(headless=True)
                context = browser.new_context(viewport={"width": 1280, "height": 800})
                page = context.new_page()
                page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

                try:
                    # 1. Authenticate via owner bootstrap UI
                    page.goto(f"{vite_url}/", wait_until="networkidle")
                    page.wait_for_url("**/login")
                    page.get_by_label("Owner Bootstrap Code").fill(bootstrap_code)
                    page.get_by_role("button", name="Authenticate Local Session").click()
                    page.get_by_role("heading", name="Control Center").wait_for(timeout=10000)

                    # 2. Import W-01 recorder JSON
                    page.get_by_role("button", name="Import recording").first.click()
                    page.get_by_label("Choose recording JSON file").set_input_files(str(RECORDER_FIXTURE))
                    page.get_by_role("button", name="Import workflow").click()
                    page.wait_for_url("**/workflows/w01-report-download", timeout=10000)

                    # 3. Execute original V1 workflow through UI
                    page.get_by_role("button", name="Execute active revision").click()
                    page.get_by_role("button", name="Confirm execution").click()
                    page.get_by_text("COMPLETED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)
                    page.get_by_text("ACTIONS_COMPLETED").first.wait_for(timeout=5000)
                    page.get_by_text("Not verified yet").wait_for(timeout=5000)
                    page.get_by_text("sales-2026-11.csv").wait_for(timeout=5000)

                    v1_run_id = page.url.rsplit("/", 1)[-1]
                    assert (artifacts_dir / v1_run_id / "sales-2026-11.csv").exists()

                    # 4. Switch fixture to V2 and run original V1 workflow -> LOCATOR_NOT_FOUND
                    fixture_app.state.force_variant = "v2"
                    page.goto(f"{vite_url}/workflows/w01-report-download", wait_until="networkidle")
                    page.get_by_role("button", name="Execute active revision").click()
                    page.get_by_role("button", name="Confirm execution").click()
                    page.get_by_text("FAILED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)
                    page.get_by_text("LOCATOR_NOT_FOUND").first.wait_for(timeout=5000)

                    # 5. Request repair proposal through UI
                    page.get_by_role("button", name="Generate repair proposal").click()
                    page.wait_for_url("**/repairs/*", timeout=10000)
                    proposal_id = page.url.rsplit("/", 1)[-1]
                    page.get_by_text("#export-csv", exact=True).wait_for(timeout=5000)
                    page.get_by_text("#download-report", exact=True).wait_for(timeout=5000)

                    # 6. Explicitly APPROVE without automatic repaired execution
                    page.get_by_role("button", name="Approve repair").click()
                    page.get_by_role("button", name="Confirm approval").click()
                    approval_banner = page.get_by_text(re.compile(r"Repair approved \(approval ([^)]+)\)")).inner_text(timeout=5000)
                    appr_match = re.search(r"approval ([^)]+)\)", approval_banner)
                    assert appr_match
                    approval_id = appr_match.group(1)

                    # 7. Explicitly confirm repaired execution
                    page.get_by_role("button", name="Execute approved repair").click()
                    page.get_by_role("button", name="Confirm repaired execution").click()
                    page.get_by_text("COMPLETED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)
                    page.get_by_text("ACTIONS_COMPLETED").first.wait_for(timeout=5000)
                    page.get_by_text("Not verified yet").wait_for(timeout=5000)

                    repaired_run_id = page.url.rsplit("/", 1)[-1]
                    assert repaired_run_id != v1_run_id
                    assert (artifacts_dir / repaired_run_id / "sales-2026-11.csv").exists()

                    # 8. Confirm original active revision remains v1 (candidate not auto-promoted)
                    page.goto(f"{vite_url}/workflows/w01-report-download", wait_until="networkidle")
                    page.get_by_text("w01-report-download:v1 (v1)").wait_for(timeout=5000)

                    # 9. Confirm replayed approval is rejected by backend using browser context fetch
                    replay_status = page.evaluate(
                        """async ({ proposalId, approvalId }) => {
                            const s = await fetch('/api/v1/auth/session', { credentials: 'same-origin' });
                            const { csrf_token } = await s.json();
                            const r = await fetch(`/api/v1/repair-proposals/${proposalId}/runs`, {
                                method: 'POST',
                                credentials: 'same-origin',
                                headers: { 'Content-Type': 'application/json', 'X-CSRF-Token': csrf_token },
                                body: JSON.stringify({ approval_id: approvalId, confirm_execution: true }),
                            });
                            return r.status;
                        }""",
                        {"proposalId": proposal_id, "approvalId": approval_id},
                    )
                    assert replay_status in {403, 409}

                    # 10. Confirm Execution Runs & Repair Center display persisted records
                    page.get_by_role("link", name="Execution Runs", exact=True).click()
                    page.get_by_text(repaired_run_id).wait_for(timeout=5000)
                    page.get_by_role("link", name="Repair Center", exact=True).click()
                    page.get_by_text(proposal_id).wait_for(timeout=5000)

                    # 11. Reload recovery, zero persistent storage, and logout
                    page.reload(wait_until="networkidle")
                    page.get_by_text(proposal_id).wait_for(timeout=5000)
                    assert page.evaluate("() => window.localStorage.length") == 0
                    assert page.evaluate("() => window.sessionStorage.length") == 0

                    page.get_by_role("button", name="Logout").click()
                    page.wait_for_url("**/login", timeout=5000)

                    unexpected_errors = [
                        e for e in console_errors
                        if "401" not in e and "404" not in e and str(replay_status) not in e
                    ]
                    assert unexpected_errors == []
                finally:
                    context.close()
                    browser.close()
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def test_real_browser_repair_denial_blocks_repaired_execution() -> None:
    tmp_dir = Path(tempfile.mkdtemp(prefix="manorax_b010_deny_"))
    try:
        with _run_fixture_8765("v2"), _run_api_and_vite(tmp_dir) as (bootstrap_code, _artifacts_dir, vite_url):
            with sync_playwright() as pw:
                browser = pw.chromium.launch(headless=True)
                context = browser.new_context(viewport={"width": 1280, "height": 800})
                page = context.new_page()

                try:
                    page.goto(f"{vite_url}/", wait_until="networkidle")
                    page.wait_for_url("**/login")
                    page.get_by_label("Owner Bootstrap Code").fill(bootstrap_code)
                    page.get_by_role("button", name="Authenticate Local Session").click()
                    page.get_by_role("heading", name="Control Center").wait_for(timeout=10000)

                    page.get_by_role("button", name="Import recording").first.click()
                    page.get_by_label("Choose recording JSON file").set_input_files(str(RECORDER_FIXTURE))
                    page.get_by_role("button", name="Import workflow").click()
                    page.wait_for_url("**/workflows/w01-report-download", timeout=10000)

                    page.get_by_role("button", name="Execute active revision").click()
                    page.get_by_role("button", name="Confirm execution").click()
                    page.get_by_text("FAILED").wait_for(timeout=30000)
                    page.get_by_role("link", name=re.compile(r"Inspect execution run")).click()
                    page.wait_for_url("**/runs/*", timeout=5000)

                    page.get_by_role("button", name="Generate repair proposal").click()
                    page.wait_for_url("**/repairs/*", timeout=10000)

                    page.get_by_role("button", name="Deny repair").click()
                    page.get_by_role("button", name="Confirm denial").click()
                    page.get_by_text("Repaired execution is blocked.").wait_for(timeout=5000)
                    assert page.get_by_role("button", name="Execute approved repair").count() == 0
                finally:
                    context.close()
                    browser.close()
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
