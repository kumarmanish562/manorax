"""TEST-006 real-browser responsive layout, navigation, keyboard, and accessibility validation."""

from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = REPO_ROOT / "frontend"
RECORDER_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "recorder-session-v1.json"

VIEWPORTS = [
    ("desktop", 1920, 1080),
    ("laptop", 1366, 768),
    ("tablet", 768, 1024),
    ("mobile", 390, 844),
    ("small_mobile", 320, 568),
]


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _port_in_use(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


def _wait_port_free(port: int, timeout: float = 15.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if not _port_in_use(port):
            return True
        time.sleep(0.1)
    return not _port_in_use(port)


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


def test_responsive_viewports_navigation_keyboard_and_accessibility() -> None:
    """Validate all routes across 5 viewports, mobile drawer, landmarks, keyboard/dialog focus, and console."""
    if not (FRONTEND_DIR / "node_modules").exists():
        pytest.skip("frontend/node_modules not installed.")
    api_port = _free_port()
    vite_port = _free_port()
    vite_url = f"http://127.0.0.1:{vite_port}"

    tmp_dir = Path(tempfile.mkdtemp(prefix="manorax_t6_ui_"))
    api_out = tmp_dir / "api_out.log"
    api_err = tmp_dir / "api_err.log"
    db_path = (tmp_dir / "t6_ui.db").as_posix()
    art_dir = (tmp_dir / "artifacts").as_posix()
    api_proc: subprocess.Popen[str] | None = None
    vite_proc: subprocess.Popen[str] | None = None

    try:
        serve_code = (
            "from pathlib import Path; import uvicorn; "
            "from manorax.api.app import create_app; from manorax.api.config import AppConfig; "
            + f"uvicorn.run(create_app(AppConfig(db_path=Path({db_path!r}), artifacts_dir=Path({art_dir!r}), "
            + f"trusted_origins=('http://127.0.0.1:{api_port}', 'http://127.0.0.1:{vite_port}'))), "
            + f"host='127.0.0.1', port={api_port}, log_level='warning')"
        )
        with open(api_out, "w", encoding="utf-8") as f_out, open(api_err, "w", encoding="utf-8") as f_err:
            api_proc = subprocess.Popen(
                [str(REPO_ROOT / ".venv" / "Scripts" / "python.exe"), "-u", "-c", serve_code],
                stdout=f_out,
                stderr=f_err,
                cwd=str(REPO_ROOT),
            )
            deadline = time.monotonic() + 45.0
            while time.monotonic() < deadline:
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{api_port}/api/v1/health", timeout=1.0) as r:
                        if r.status == 200:
                            break
                except Exception:
                    time.sleep(0.1)
            else:
                raise RuntimeError(f"FastAPI backend did not start on {api_port}")

        vite_bin = FRONTEND_DIR / "node_modules" / "vite" / "bin" / "vite.js"
        vite_env = dict(os.environ)
        vite_env["MANORAX_VITE_PORT"] = str(vite_port)
        vite_env["MANORAX_API_TARGET"] = f"http://127.0.0.1:{api_port}"
        vite_proc = subprocess.Popen(
            ["node", str(vite_bin), "--host", "127.0.0.1", "--port", str(vite_port)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            cwd=str(FRONTEND_DIR),
            env=vite_env,
        )
        deadline = time.monotonic() + 20.0
        while time.monotonic() < deadline:
            try:
                with urllib.request.urlopen(f"{vite_url}/", timeout=1.0) as r:
                    if r.status == 200:
                        break
            except Exception:
                time.sleep(0.15)
        else:
            raise RuntimeError(f"Vite dev server did not start on {vite_port}")

        m = None
        dl_boot = time.monotonic() + 10.0
        while time.monotonic() < dl_boot:
            m = re.search(r"One-time bootstrap code \(expires in \d+s\): (\S+)", api_out.read_text(encoding="utf-8"))
            if m:
                break
            time.sleep(0.1)
        assert m, "Bootstrap code not found in backend stdout"
        bootstrap_code = m.group(1)

        page_errors: list[str] = []
        console_errors: list[str] = []

        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1366, "height": 768})
            page = context.new_page()
            page.on("pageerror", lambda err: page_errors.append(str(err)))
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

            try:
                # 1. Login accessibility & keyboard flow
                page.goto(f"{vite_url}/login", wait_until="networkidle")
                boot_input = page.get_by_label("Owner Bootstrap Code")
                boot_input.focus()
                assert page.evaluate("() => document.activeElement?.tagName") == "INPUT"
                boot_input.fill(bootstrap_code)
                page.get_by_role("button", name="Authenticate Local Session").click()
                page.get_by_role("heading", name="Control Center").wait_for(timeout=10000)
                # Initial /login session check produces an expected 401; assert zero console errors after login
                console_errors.clear()

                # 2. Import W-01 recording via API in-page so detail routes have real data
                rec_payload = json.loads(RECORDER_FIXTURE.read_text(encoding="utf-8"))
                page.goto(f"{vite_url}/workflows", wait_until="networkidle")
                page.get_by_role("button", name="Import Recording").first.click()
                import_dialog = page.get_by_role("dialog")
                import_dialog.wait_for(timeout=5000)
                # Escape closes import dialog and restores focus
                page.keyboard.press("Escape")
                import_dialog.wait_for(state="hidden", timeout=5000)

                # Import recording via file chooser
                page.get_by_role("button", name="Import Recording").first.click()
                import_dialog.wait_for(timeout=5000)
                rec_file = tmp_dir / "recorder-session-v1.json"
                rec_file.write_text(json.dumps(rec_payload), encoding="utf-8")
                import_dialog.locator('input[type="file"]').set_input_files(str(rec_file))
                page.get_by_role("button", name="Import workflow").click()
                page.wait_for_url("**/workflows/w01-report-download", timeout=10000)
                page.get_by_role("heading", name=re.compile(r"W-01", re.I)).wait_for(timeout=10000)

                # 3. Dialog keyboard & focus containment check on WorkflowDetailPage
                page.get_by_role("button", name="Execute active revision").click()
                exec_dialog = page.get_by_role("dialog")
                exec_dialog.wait_for(timeout=5000)
                assert page.evaluate("() => !!document.activeElement?.closest('[role=\"dialog\"]')")
                page.keyboard.press("Escape")
                exec_dialog.wait_for(state="hidden", timeout=5000)

                # 4. Landmark, positive tabindex, and multi-viewport overflow checks across all routes
                routes = [
                    ("/", "Control Center"),
                    ("/workflows", "Workflows"),
                    ("/workflows/w01-report-download", "W-01"),
                    ("/runs", "Execution Runs"),
                    ("/repairs", "Repair Center"),
                    ("/verification", "Verification"),
                    ("/audit", "Audit History"),
                    ("/settings", "Local Settings"),
                    ("/unknown-route-404", "Page Not Found"),
                ]

                for vp_name, width, height in VIEWPORTS:
                    page.set_viewport_size({"width": width, "height": height})
                    for route, heading_pattern in routes:
                        page.goto(f"{vite_url}{route}", wait_until="networkidle")
                        page.get_by_role("heading", level=1, name=re.compile(heading_pattern, re.I)).wait_for(timeout=10000)
                        metrics = page.evaluate(
                            """() => ({
                                scrollWidth: document.documentElement.scrollWidth,
                                clientWidth: document.documentElement.clientWidth,
                                hasMain: !!document.querySelector('main'),
                                hasHeader: !!document.querySelector('header'),
                                hasNav: !!document.querySelector('nav[aria-label="Primary navigation"]'),
                                positiveTabIndexCount: document.querySelectorAll('[tabindex]:not([tabindex="0"]):not([tabindex="-1"])').length,
                            })"""
                        )
                        assert metrics["hasMain"], f"Missing <main> on {route} ({vp_name})"
                        assert metrics["hasHeader"], f"Missing <header> on {route} ({vp_name})"
                        assert metrics["hasNav"], f"Missing primary <nav> on {route} ({vp_name})"
                        assert metrics["positiveTabIndexCount"] == 0, f"Positive tabindex on {route} ({vp_name})"
                        assert metrics["scrollWidth"] <= metrics["clientWidth"], (
                            f"Horizontal overflow on {route} at {vp_name} ({width}x{height}): "
                            f"scrollWidth={metrics['scrollWidth']} > clientWidth={metrics['clientWidth']}"
                        )

                    # Mobile navigation drawer open, Escape dismiss, reopen, navigate, and close
                    if width < 1024:
                        open_btn = page.get_by_role("button", name="Open navigation menu")
                        open_btn.click()
                        nav_dialog = page.get_by_role("dialog", name="Mobile navigation")
                        nav_dialog.wait_for(timeout=5000)
                        page.keyboard.press("Escape")
                        nav_dialog.wait_for(state="hidden", timeout=5000)
                        open_btn.click()
                        nav_dialog.wait_for(timeout=5000)
                        nav_dialog.get_by_role("link", name="Workflows").click()
                        page.wait_for_url("**/workflows", timeout=5000)
                        nav_dialog.wait_for(state="hidden", timeout=5000)

                assert page_errors == [], f"Unexpected page errors: {page_errors}"
                # Filter expected 404/401 fetch noise only if any occurred; none expected on these routes
                assert console_errors == [], f"Unexpected console errors: {console_errors}"
            finally:
                context.close()
                browser.close()
    finally:
        _terminate_tree(vite_proc)
        _terminate_tree(api_proc)
        shutil.rmtree(tmp_dir, ignore_errors=True)
