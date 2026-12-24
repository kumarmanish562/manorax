"""OPS-R01 isolated startup, ownership verification, and safe shutdown script tests."""

from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
START_SCRIPT = REPO_ROOT / "scripts" / "start-local.ps1"
STOP_SCRIPT = REPO_ROOT / "scripts" / "stop-local.ps1"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _port_in_use(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


def _wait_ports_free(ports: tuple[int, ...], timeout: float = 15.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if all(not _port_in_use(p) for p in ports):
            return True
        time.sleep(0.15)
    return all(not _port_in_use(p) for p in ports)


@pytest.mark.skipif(os.name != "nt", reason="PowerShell local startup helpers are Windows-specific.")
def test_ops_r01_isolated_startup_ownership_and_safe_shutdown(tmp_path: Path) -> None:
    """Validate isolated start-local.ps1, rich ownership metadata, stale-PID refusal, and stop-local.ps1."""
    fixture_port = _free_port()
    backend_port = _free_port()
    frontend_port = _free_port()
    if not (REPO_ROOT / "frontend" / "node_modules").exists():
        pytest.skip("frontend/node_modules not installed.")

    runtime_dir = tmp_path / "isolated_runtime"
    pid_file = runtime_dir / "local-pids.json"
    db_path = runtime_dir / "isolated.db"
    artifacts_dir = runtime_dir / "artifacts"

    # 1. Stale/mismatched PID ownership record must NOT terminate an unrelated test-owned process
    unrelated = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
    try:
        stale_pid_file = tmp_path / "stale-pids.json"
        stale_pid_file.write_text(
            json.dumps(
                {
                    "schema_version": "1.0",
                    "services": {
                        "fixture": {
                            "role": "fixture",
                            "pid": unrelated.pid,
                            "start_time_utc": "1999-01-01T00:00:00.0000000Z",
                            "executable": sys.executable,
                        }
                    },
                }
            ),
            encoding="utf-8",
        )
        res_stale = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(STOP_SCRIPT), "-PidFile", str(stale_pid_file)],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        assert res_stale.returncode == 0
        assert unrelated.poll() is None, "stop-local.ps1 must refuse to kill a process with mismatched start_time_utc"
    finally:
        unrelated.terminate()
        unrelated.wait(timeout=5)

    # 2. Isolated start-local.ps1 startup + readiness + isolated DB/artifacts + safe stop-local.ps1
    try:
        res_start = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(START_SCRIPT),
                "-Variant",
                "v1",
                "-RuntimeDir",
                str(runtime_dir),
                "-DbPath",
                str(db_path),
                "-ArtifactsDir",
                str(artifacts_dir),
                "-PidFile",
                str(pid_file),
                "-FixturePort",
                str(fixture_port),
                "-BackendPort",
                str(backend_port),
                "-FrontendPort",
                str(frontend_port),
            ],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        assert res_start.returncode == 0, f"start-local.ps1 failed: stdout={res_start.stdout}\nstderr={res_start.stderr}"
        assert pid_file.exists()
        assert db_path.exists()
        assert artifacts_dir.exists()

        ownership = json.loads(pid_file.read_text(encoding="utf-8-sig"))
        for svc_name in ("fixture", "backend", "frontend"):
            svc = ownership["services"][svc_name]
            assert isinstance(svc["pid"], int) and svc["pid"] > 0
            assert svc["start_time_utc"]
            assert svc["executable"]
            assert svc["role"] == svc_name

        for url in (
            f"http://127.0.0.1:{fixture_port}/health",
            f"http://127.0.0.1:{backend_port}/api/v1/health",
            f"http://127.0.0.1:{frontend_port}/",
        ):
            with urllib.request.urlopen(url, timeout=5.0) as resp:
                assert resp.status == 200
    finally:
        res_stop = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(STOP_SCRIPT), "-PidFile", str(pid_file)],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        assert res_stop.returncode == 0
        assert not pid_file.exists()
        # Repeated shutdown is safe
        res_stop_2 = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(STOP_SCRIPT), "-PidFile", str(pid_file)],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        assert res_stop_2.returncode == 0
        assert _wait_ports_free((fixture_port, backend_port, frontend_port), timeout=15.0)
