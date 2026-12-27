"""TEST-005 reliability, bounded execution, descendant termination, recovery, approval, and perf tests."""

from __future__ import annotations

import json
import socket
import statistics
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pytest
import uvicorn
from sqlalchemy import text

from fixture.app import create_app as create_fixture_app
from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.api.services.execution_worker import ExecutionTask, ExecutionWorker, is_process_alive
from manorax.database import create_sqlite_engine, init_database, session_scope
from manorax.db_models import ApplicationJobModel, ApprovalModel, ExecutionReservationModel
from manorax.execution_schemas import RuntimePolicy
from manorax.generator import compute_workflow_hash, generate_workflow
from manorax.schemas import RecorderSession
from manorax.store import ExecutionBusyError, ManoraxStore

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
        raise RuntimeError("API server failed to start")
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
        raise RuntimeError("Fixture server failed to start on 8765")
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
) -> tuple[int, dict[str, Any]]:
    data = None if json_body is None else json.dumps(json_body).encode("utf-8")
    req_h = dict(headers or {})
    if json_body is not None:
        req_h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30.0) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8")
        return exc.code, json.loads(raw) if raw else {}


def _bootstrap(base_url: str, code: str) -> tuple[str, str]:
    s, body = _http_req(f"{base_url}/api/v1/auth/bootstrap", method="POST", json_body={"bootstrap_code": code})
    assert s == 200
    return body["session_token"], body["csrf_token"]


def _poll_job(base_url: str, job_id: str, headers: dict[str, str]) -> dict[str, Any]:
    deadline = time.monotonic() + 60.0
    while time.monotonic() < deadline:
        s, job = _http_req(f"{base_url}/api/v1/jobs/{job_id}", headers=headers)
        assert s == 200
        if job["status"] in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
            return job
        time.sleep(0.15)
    raise AssertionError(f"Job {job_id} did not reach terminal state")


def test_exe_r01_descendant_process_termination_and_unconfirmed_lock(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """EXE-R01: Job Object terminates real child descendant on timeout; unconfirmed termination retains ORPHANED_LOCKED."""
    engine = create_sqlite_engine(tmp_path / "exe_r01.db")
    init_database(engine)
    store = ManoraxStore(engine)
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))
    wf = generate_workflow(RecorderSession.model_validate(rec, strict=True))
    wf_hash = compute_workflow_hash(wf)
    store.save_initial_workflow(wf)

    child_pid_file = tmp_path / "child.pid"
    real_popen = subprocess.Popen

    def _spawning_popen(cmd: Any, *args: Any, **kwargs: Any) -> Any:
        if isinstance(cmd, list) and "manorax.api.services.worker_runner" in cmd:
            script = (
                "import subprocess, sys, time; from pathlib import Path; "
                "sys.stdin.read(); "
                f"c = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); "
                f"Path({str(child_pid_file)!r}).write_text(str(c.pid), encoding='utf-8'); "
                "time.sleep(60)"
            )
            return real_popen([sys.executable, "-c", script], *args, **kwargs)
        return real_popen(cmd, *args, **kwargs)

    monkeypatch.setattr("manorax.api.services.execution_worker.subprocess.Popen", _spawning_popen)

    worker = ExecutionWorker(store, tmp_path / "artifacts", execution_timeout_seconds=1.0)
    worker.start()
    try:
        store.acquire_execution_reservation_and_job(
            job_id="job-tree-1",
            reservation_id="res-tree-1",
            workflow_id=wf.workflow_id,
            revision_id="w01-report-download:v1",
            job_type="RUN_WORKFLOW",
        )
        worker.submit(
            ExecutionTask(
                job_id="job-tree-1",
                reservation_id="res-tree-1",
                run_id="run-tree-1",
                workflow=wf,
                workflow_hash=wf_hash,
                policy=RuntimePolicy(),
                run_dir=tmp_path / "artifacts" / "run-tree-1",
            )
        )
        deadline = time.monotonic() + 15.0
        while time.monotonic() < deadline:
            job = store.get_job("job-tree-1")
            if job is not None and job.status == "OUTCOME_UNKNOWN":
                break
            time.sleep(0.1)
        job = store.get_job("job-tree-1")
        res = store.get_reservation("res-tree-1")
        assert job is not None and job.status == "OUTCOME_UNKNOWN"
        assert job.error_code == "EXECUTION_TIMEOUT"
        assert res is not None and res.status == "ORPHANED"
        assert child_pid_file.exists()
        child_pid = int(child_pid_file.read_text(encoding="utf-8").strip())
        # Give OS brief moment to finish handle cleanup
        wait_dead = time.monotonic() + 5.0
        while time.monotonic() < wait_dead and is_process_alive(child_pid):
            time.sleep(0.05)
        assert not is_process_alive(child_pid)
    finally:
        worker.shutdown()

    # Simulated unconfirmed termination -> ORPHANED_LOCKED retains blocking reservation
    monkeypatch.setattr(ExecutionWorker, "_terminate_process_tree", lambda self, proc, job_obj: False)
    worker2 = ExecutionWorker(store, tmp_path / "artifacts", execution_timeout_seconds=0.5)
    worker2.start()
    try:
        store.acquire_execution_reservation_and_job(
            job_id="job-lock-1",
            reservation_id="res-lock-1",
            workflow_id=wf.workflow_id,
            revision_id="w01-report-download:v1",
            job_type="RUN_WORKFLOW",
        )
        worker2.submit(
            ExecutionTask(
                job_id="job-lock-1",
                reservation_id="res-lock-1",
                run_id="run-lock-1",
                workflow=wf,
                workflow_hash=wf_hash,
                policy=RuntimePolicy(),
                run_dir=tmp_path / "artifacts" / "run-lock-1",
            )
        )
        deadline = time.monotonic() + 15.0
        while time.monotonic() < deadline:
            job2 = store.get_job("job-lock-1")
            if job2 is not None and job2.status == "OUTCOME_UNKNOWN":
                break
            time.sleep(0.1)
        job2 = store.get_job("job-lock-1")
        res2 = store.get_reservation("res-lock-1")
        assert job2 is not None and job2.error_code == "TERMINATION_UNCONFIRMED"
        assert res2 is not None and res2.status == "ORPHANED_LOCKED"

        with pytest.raises(ExecutionBusyError):
            store.acquire_execution_reservation_and_job(
                job_id="job-blocked-2",
                reservation_id="res-blocked-2",
                workflow_id=wf.workflow_id,
                revision_id="w01-report-download:v1",
                job_type="RUN_WORKFLOW",
            )
    finally:
        worker2.shutdown()
        store.engine.dispose()


def test_exe_r02_restart_recovery_sqlite_integrity_and_approval_recovery(tmp_path: Path) -> None:
    """EXE-R02 & REP-UI-R01: Interrupted recovery, SQLite integrity, expired & restart-invalidated approvals."""
    db_path = tmp_path / "recovery.db"
    codes_1: list[str] = []
    app1 = create_app(
        AppConfig(db_path=db_path, artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes_1.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_fixture_8765("v2"), _run_api_server(app1) as base_url:
        token, csrf = _bootstrap(base_url, codes_1[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        assert _http_req(f"{base_url}/api/v1/workflows/import", method="POST", headers=mut_h, json_body={"session": rec})[0] == 201
        _, j1 = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        j1_done = _poll_job(base_url, j1["job_id"], auth_h)
        assert j1_done["status"] == "FAILED"

        s_p, prop = _http_req(f"{base_url}/api/v1/runs/{j1_done['run_id']}/repair-proposals", method="POST", headers=mut_h)
        assert s_p == 201
        prop_id = prop["proposal_id"]

        s_a, appr = _http_req(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/decision",
            method="POST",
            headers=mut_h,
            json_body={"decision": "APPROVE"},
        )
        assert s_a == 200
        appr_id = appr["approval_id"]

        # Force approval expired and confirm rejection (no job created)
        with session_scope(app1.state.store.session_factory) as session:
            appr_row = session.get(ApprovalModel, appr_id)
            assert appr_row is not None
            appr_row.expires_at = (datetime.now(timezone.utc) - timedelta(minutes=5)).isoformat().replace("+00:00", "Z")

        s_exp, _ = _http_req(
            f"{base_url}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h,
            json_body={"approval_id": appr_id},
        )
        assert s_exp in {403, 409}

        # Restore future expiry, but then restart app against same DB -> in-memory ApprovalVault invalidated
        with session_scope(app1.state.store.session_factory) as session:
            appr_row = session.get(ApprovalModel, appr_id)
            assert appr_row is not None
            appr_row.expires_at = (datetime.now(timezone.utc) + timedelta(minutes=30)).isoformat().replace("+00:00", "Z")

            # Seed an interrupted RUNNING job with dead PID 999999
            app1.state.store.acquire_execution_reservation_and_job(
                job_id="job-interrupted-1",
                reservation_id="res-interrupted-1",
                workflow_id="w01-report-download",
                revision_id="w01-report-download:v1",
                job_type="RUN_WORKFLOW",
            )
            app1.state.store.mark_job_running("job-interrupted-1", worker_pid=999999, reservation_id="res-interrupted-1")

    # Restart app2 against same SQLite DB
    codes_2: list[str] = []
    app2 = create_app(
        AppConfig(db_path=db_path, artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes_2.append(c),
    )
    with _run_api_server(app2) as base_url_2:
        token2, csrf2 = _bootstrap(base_url_2, codes_2[0])
        auth_h2 = {"X-Manorax-Token": token2}
        mut_h2 = {"X-Manorax-Token": token2, "X-CSRF-Token": csrf2}

        s_j, int_job = _http_req(f"{base_url_2}/api/v1/jobs/job-interrupted-1", headers=auth_h2)
        assert s_j == 200 and int_job["status"] == "OUTCOME_UNKNOWN"

        # Restart-invalidated ApprovalVault rejects repaired execution
        s_vault, _ = _http_req(
            f"{base_url_2}/api/v1/repair-proposals/{prop_id}/runs",
            method="POST",
            headers=mut_h2,
            json_body={"approval_id": appr_id},
        )
        assert s_vault in {403, 409}

        # SQLite integrity and foreign key checks
        with session_scope(app2.state.store.session_factory) as session:
            assert session.execute(text("PRAGMA integrity_check")).scalar() == "ok"
            assert session.execute(text("PRAGMA foreign_key_check")).fetchall() == []
            assert session.get(ApplicationJobModel, "job-interrupted-1") is not None
            res_row = session.get(ExecutionReservationModel, "res-interrupted-1")
            assert res_row is not None and res_row.status == "ORPHANED"


def test_performance_baseline_measurements(tmp_path: Path) -> None:
    """Measure actual latencies with time.perf_counter for TEST-005 baseline reporting."""
    t0 = time.perf_counter()
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "perf.db", artifacts_dir=tmp_path / "artifacts"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    startup_ms = (time.perf_counter() - t0) * 1000.0
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_fixture_8765("v1"), _run_api_server(app) as base_url:
        token, csrf = _bootstrap(base_url, codes[0])
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        imp_t = []
        for _ in range(3):
            s = time.perf_counter()
            code, _ = _http_req(f"{base_url}/api/v1/workflows/import", method="POST", headers=mut_h, json_body={"session": rec})
            imp_t.append((time.perf_counter() - s) * 1000.0)
            assert code in {200, 201}

        list_t = []
        for _ in range(5):
            s = time.perf_counter()
            code, _ = _http_req(f"{base_url}/api/v1/workflows", headers=auth_h)
            list_t.append((time.perf_counter() - s) * 1000.0)
            assert code == 200

        s_disp = time.perf_counter()
        code, j = _http_req(f"{base_url}/api/v1/workflows/w01-report-download/runs", method="POST", headers=mut_h, json_body={})
        disp_ms = (time.perf_counter() - s_disp) * 1000.0
        assert code == 202

        s_exec = time.perf_counter()
        j_done = _poll_job(base_url, j["job_id"], auth_h)
        exec_ms = (time.perf_counter() - s_exec) * 1000.0
        assert j_done["status"] == "COMPLETED"

        s_ver = time.perf_counter()
        v_code, v_body = _http_req(f"{base_url}/api/v1/runs/{j_done['run_id']}/verify", method="POST", headers=mut_h)
        ver_ms = (time.perf_counter() - s_ver) * 1000.0
        assert v_code == 201 and v_body["status"] == "VERIFIED"

        print(
            f"PERF_BASELINE startup_ms={startup_ms:.2f} "
            f"import_med_ms={statistics.median(imp_t):.2f} "
            f"list_med_ms={statistics.median(list_t):.2f} "
            f"dispatch_ms={disp_ms:.2f} exec_v1_ms={exec_ms:.2f} verify_ms={ver_ms:.2f}"
        )


def _win32_descendants(root_pid: int) -> list[tuple[int, str]]:
    """Enumerate all live descendant (pid, exe_name) pairs of root_pid on Windows."""
    import ctypes
    from ctypes import wintypes

    TH32CS_SNAPPROCESS = 0x00000002

    class PROCESSENTRY32W(ctypes.Structure):
        _fields_ = [
            ("dwSize", wintypes.DWORD),
            ("cntUsage", wintypes.DWORD),
            ("th32ProcessID", wintypes.DWORD),
            ("th32DefaultHeapID", ctypes.POINTER(ctypes.c_ulong)),
            ("th32ModuleID", wintypes.DWORD),
            ("cntThreads", wintypes.DWORD),
            ("th32ParentProcessID", wintypes.DWORD),
            ("pcPriClassBase", wintypes.LONG),
            ("dwFlags", wintypes.DWORD),
            ("szExeFile", ctypes.c_wchar * 260),
        ]

    kernel32 = ctypes.windll.kernel32
    snap = kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    if snap == wintypes.HANDLE(-1).value:
        return []
    children_map: dict[int, list[tuple[int, str]]] = {}
    try:
        entry = PROCESSENTRY32W()
        entry.dwSize = ctypes.sizeof(PROCESSENTRY32W)
        if kernel32.Process32FirstW(snap, ctypes.byref(entry)):
            while True:
                children_map.setdefault(entry.th32ParentProcessID, []).append(
                    (int(entry.th32ProcessID), str(entry.szExeFile))
                )
                if not kernel32.Process32NextW(snap, ctypes.byref(entry)):
                    break
    finally:
        kernel32.CloseHandle(snap)

    result: list[tuple[int, str]] = []
    stack = list(children_map.get(root_pid, []))
    seen: set[int] = set()
    while stack:
        pid, name = stack.pop()
        if pid in seen:
            continue
        seen.add(pid)
        result.append((pid, name))
        stack.extend(children_map.get(pid, []))
    return result


@pytest.mark.skipif(sys.platform != "win32", reason="Windows Job Object descendant test.")
def test_exe_r01_real_playwright_chromium_descendant_termination(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """EXE-R01: Job Object terminates real Playwright driver and Chromium descendants on timeout."""
    engine = create_sqlite_engine(tmp_path / "exe_r01_browser.db")
    init_database(engine)
    store = ManoraxStore(engine)
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))
    wf = generate_workflow(RecorderSession.model_validate(rec, strict=True))
    wf_hash = compute_workflow_hash(wf)
    store.save_initial_workflow(wf)

    ready_file = tmp_path / "browser_ready.txt"
    real_popen = subprocess.Popen
    spawned_worker_pids: list[int] = []

    def _playwright_popen(cmd: Any, *args: Any, **kwargs: Any) -> Any:
        if isinstance(cmd, list) and "manorax.api.services.worker_runner" in cmd:
            script = (
                "import os, sys, time; from pathlib import Path; "
                "from playwright.sync_api import sync_playwright; "
                "sys.stdin.read(); "
                "p = sync_playwright().start(); "
                "b = p.chromium.launch(headless=True); "
                f"Path({str(ready_file)!r}).write_text(str(os.getpid()), encoding='utf-8'); "
                "time.sleep(60)"
            )
            proc = real_popen([sys.executable, "-c", script], *args, **kwargs)
            spawned_worker_pids.append(proc.pid)
            return proc
        return real_popen(cmd, *args, **kwargs)

    monkeypatch.setattr("manorax.api.services.execution_worker.subprocess.Popen", _playwright_popen)

    worker = ExecutionWorker(store, tmp_path / "artifacts", execution_timeout_seconds=12.0)
    worker.start()
    descendants: list[tuple[int, str]] = []
    try:
        store.acquire_execution_reservation_and_job(
            job_id="job-pw-tree",
            reservation_id="res-pw-tree",
            workflow_id=wf.workflow_id,
            revision_id="w01-report-download:v1",
            job_type="RUN_WORKFLOW",
        )
        worker.submit(
            ExecutionTask(
                job_id="job-pw-tree",
                reservation_id="res-pw-tree",
                run_id="run-pw-tree",
                workflow=wf,
                workflow_hash=wf_hash,
                policy=RuntimePolicy(),
                run_dir=tmp_path / "artifacts" / "run-pw-tree",
            )
        )
        # Wait until Playwright + Chromium have actually started, then snapshot descendants before timeout
        ready_deadline = time.monotonic() + 10.0
        while time.monotonic() < ready_deadline and not ready_file.exists():
            time.sleep(0.05)
        assert ready_file.exists(), "Playwright + Chromium worker did not reach ready state before timeout"
        worker_pid = int(ready_file.read_text(encoding="utf-8").strip())
        descendants = _win32_descendants(worker_pid)
        names_lower = [name.lower() for _, name in descendants]
        assert any("node" in n for n in names_lower), f"Expected Playwright driver descendant, got {descendants}"
        assert any("chrome" in n for n in names_lower), f"Expected Chromium descendant, got {descendants}"

        # Wait for ExecutionWorker timeout to terminate the tree
        term_deadline = time.monotonic() + 20.0
        while time.monotonic() < term_deadline:
            job = store.get_job("job-pw-tree")
            if job is not None and job.status == "OUTCOME_UNKNOWN":
                break
            time.sleep(0.1)
        job = store.get_job("job-pw-tree")
        res = store.get_reservation("res-pw-tree")
        assert job is not None and job.status == "OUTCOME_UNKNOWN"
        assert job.error_code == "EXECUTION_TIMEOUT"
        assert res is not None and res.status == "ORPHANED"

        wait_dead = time.monotonic() + 5.0
        while time.monotonic() < wait_dead and (
            is_process_alive(worker_pid) or any(is_process_alive(pid) for pid, _ in descendants)
        ):
            time.sleep(0.05)
        assert not is_process_alive(worker_pid)
        for pid, name in descendants:
            assert not is_process_alive(pid), f"Descendant {name} (PID {pid}) survived Job Object termination"
    finally:
        worker.shutdown()
