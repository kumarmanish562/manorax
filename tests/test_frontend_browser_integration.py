"""Real-browser Playwright integration test for BUILD-008 React + Vite + FastAPI auth & proxy."""

from __future__ import annotations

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


def test_frontend_vite_proxy_bootstrap_refresh_logout_and_responsive_layout() -> None:
    if not (FRONTEND_DIR / "node_modules").exists():
        pytest.skip("frontend/node_modules not installed.")
    api_port = _free_port()
    vite_port = _free_port()
    vite_url = f"http://127.0.0.1:{vite_port}"

    tmp_dir = Path(tempfile.mkdtemp(prefix="manorax_b8_e2e_"))
    api_out = tmp_dir / "api_out.log"
    api_err = tmp_dir / "api_err.log"
    db_path = (tmp_dir / "b8_e2e.db").as_posix()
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

        m = re.search(r"One-time bootstrap code \(expires in \d+s\): (\S+)", api_out.read_text(encoding="utf-8"))
        assert m, "Bootstrap code not found in backend stdout"
        bootstrap_code = m.group(1)

        console_errors: list[str] = []
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 800})
            page = context.new_page()
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

            try:
                # 1. Unauthenticated protected route redirects to /login & health indicator connects via proxy
                page.goto(f"{vite_url}/workflows", wait_until="networkidle")
                page.wait_for_url("**/login")
                page.get_by_text("Connected · v0.2.0").wait_for(timeout=10000)

                # 2. Authenticate via owner bootstrap code
                page.get_by_label("Owner Bootstrap Code").fill(bootstrap_code)
                page.get_by_role("button", name="Authenticate Local Session").click()
                page.get_by_role("heading", name="Control Center").wait_for(timeout=10000)

                # 3. No session or bootstrap credentials in persistent storage
                ls_len = page.evaluate("() => window.localStorage.length")
                ss_len = page.evaluate("() => window.sessionStorage.length")
                assert ls_len == 0 and ss_len == 0

                # 4. Reload browser -> HttpOnly cookie + GET /api/v1/auth/session recovers session & CSRF
                page.reload(wait_until="networkidle")
                page.get_by_role("heading", name="Control Center").wait_for(timeout=10000)

                # 5. Mobile viewport layout renders cleanly with mobile menu button
                page.set_viewport_size({"width": 390, "height": 844})
                page.get_by_role("button", name="Open navigation menu").wait_for(timeout=5000)

                # 6. Logout via CSRF-protected POST /api/v1/auth/logout -> redirects to /login
                page.get_by_role("button", name="Logout").click()
                page.wait_for_url("**/login")

                # 7. Refreshing after logout stays on /login (session invalidated)
                page.reload(wait_until="networkidle")
                page.wait_for_url("**/login")
                page.get_by_role("button", name="Authenticate Local Session").wait_for(timeout=5000)

                # Filter expected 401 console log from initial/post-logout session check
                unexpected_errors = [e for e in console_errors if "401" not in e]
                assert unexpected_errors == []
            finally:
                context.close()
                browser.close()
    finally:
        _terminate_tree(vite_proc)
        _terminate_tree(api_proc)
        shutil.rmtree(tmp_dir, ignore_errors=True)
