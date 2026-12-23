"""Bounded subprocess ExecutionWorker with Windows Job Object tree containment (COR-003-02)."""

from __future__ import annotations

import ctypes
import json
import os
import queue
import subprocess
import sys
import threading
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.schemas import Workflow
from manorax.store import ManoraxStore


class WorkerUnavailableError(RuntimeError):
    """Raised when the bounded execution queue is full or the worker is shutting down."""


@dataclass(frozen=True)
class ExecutionTask:
    """Trusted server-resolved execution payload passed to ExecutionWorker."""

    job_id: str
    reservation_id: str
    run_id: str
    workflow: Workflow
    workflow_hash: str
    policy: RuntimePolicy
    run_dir: Path
    db_path: Path | str | None = None
    repair_approval_json: str | None = None
    repair_proposal_json: str | None = None
    original_workflow_json: str | None = None
    promoted_auth_json: str | None = None


class _WindowsJobObject:
    """Minimal ctypes wrapper for Windows Job Object with KILL_ON_JOB_CLOSE."""

    JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x00002000
    JobObjectExtendedLimitInformation = 9

    def __init__(self) -> None:
        self._handle: int | None = None
        if sys.platform != "win32":
            return
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.CreateJobObjectW(None, None)
        if not handle:
            return
        # JOBOBJECT_EXTENDED_LIMIT_INFORMATION (x64-safe 144 bytes buffer; LimitFlags at offset 16)
        buf = ctypes.create_string_buffer(144)
        ctypes.c_uint32.from_buffer(buf, 16).value = self.JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        ok = kernel32.SetInformationJobObject(
            handle,
            self.JobObjectExtendedLimitInformation,
            buf,
            ctypes.sizeof(buf),
        )
        if ok:
            self._handle = handle
        else:
            kernel32.CloseHandle(handle)

    def assign(self, proc: subprocess.Popen[str]) -> bool:
        if sys.platform == "win32" and self._handle and getattr(proc, "_handle", None):
            ok = ctypes.windll.kernel32.AssignProcessToJobObject(self._handle, int(proc._handle))
            return bool(ok)
        return False

    def terminate_and_close(self) -> None:
        if sys.platform == "win32" and self._handle:
            kernel32 = ctypes.windll.kernel32
            kernel32.TerminateJobObject(self._handle, 1)
            kernel32.CloseHandle(self._handle)
            self._handle = None

    def close(self) -> None:
        if sys.platform == "win32" and self._handle:
            ctypes.windll.kernel32.CloseHandle(self._handle)
            self._handle = None


def is_process_alive(pid: int) -> bool:
    """Check whether a local OS process with the given PID is still running."""
    if pid <= 0:
        return False
    if sys.platform == "win32":
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        STILL_ACTIVE = 259
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
        if not handle:
            return False
        try:
            exit_code = ctypes.c_ulong()
            if kernel32.GetExitCodeProcess(handle, ctypes.byref(exit_code)):
                return exit_code.value == STILL_ACTIVE
            return False
        finally:
            kernel32.CloseHandle(handle)
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


class ExecutionWorker:
    """Single-slot bounded background worker owning subprocess execution and cleanup."""

    def __init__(
        self,
        store: ManoraxStore,
        artifacts_dir: Path,
        *,
        execution_timeout_seconds: float = 30.0,
        max_queued_jobs: int = 1,
        custom_runner: Callable[[ExecutionTask], RunResult] | None = None,
    ) -> None:
        self._store = store
        self._artifacts_dir = artifacts_dir
        self._timeout_seconds = float(execution_timeout_seconds)
        self._queue: queue.Queue[ExecutionTask | None] = queue.Queue(maxsize=max_queued_jobs)
        self._custom_runner = custom_runner
        self._state_lock = threading.Lock()
        self._started = False
        self._shutting_down = False
        self._thread: threading.Thread | None = None
        self._active_proc: subprocess.Popen[str] | None = None
        self._active_job_obj: _WindowsJobObject | None = None

    def start(self) -> None:
        with self._state_lock:
            if self._started:
                return
            self._shutting_down = False
            self._started = True
            self._thread = threading.Thread(target=self._worker_loop, name="manorax-exec-worker", daemon=True)
            self._thread.start()

    def submit(self, task: ExecutionTask) -> None:
        with self._state_lock:
            if not self._started or self._shutting_down:
                raise WorkerUnavailableError("Execution worker is not accepting jobs.")
            try:
                self._queue.put_nowait(task)
            except queue.Full as exc:
                raise WorkerUnavailableError("Execution queue is full.") from exc

    def _terminate_process_tree(self, proc: subprocess.Popen[str], job_obj: _WindowsJobObject | None) -> bool:
        """Terminate subprocess tree and confirm OS exit before returning."""
        if job_obj is not None:
            job_obj.terminate_and_close()
        if proc.poll() is None:
            try:
                proc.terminate()
                proc.wait(timeout=3.0)
            except subprocess.TimeoutExpired:
                pass
        if proc.poll() is None and sys.platform == "win32":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                capture_output=True,
                check=False,
                timeout=5.0,
            )
            try:
                proc.wait(timeout=3.0)
            except subprocess.TimeoutExpired:
                pass
        elif proc.poll() is None:
            proc.kill()
            try:
                proc.wait(timeout=3.0)
            except subprocess.TimeoutExpired:
                pass
        return proc.poll() is not None

    def _execute_in_subprocess(self, task: ExecutionTask) -> tuple[RunResult | None, str | None, bool]:
        """Run execute_workflow in isolated subprocess. Returns (RunResult|None, error_code, confirmed_stopped)."""
        task.run_dir.mkdir(parents=True, exist_ok=True)
        payload_dict: dict[str, object] = {
            "workflow_json": task.workflow.model_dump_json(),
            "policy_json": task.policy.model_dump_json(),
            "output_dir": str(task.run_dir),
            "run_id": task.run_id,
            "expected_workflow_hash": task.workflow_hash,
        }
        if task.repair_approval_json is not None:
            payload_dict["db_path"] = str(task.db_path) if task.db_path is not None else ""
            payload_dict["repair_approval_json"] = task.repair_approval_json
            payload_dict["repair_proposal_json"] = task.repair_proposal_json
            payload_dict["original_workflow_json"] = task.original_workflow_json
        if task.promoted_auth_json is not None:
            payload_dict["db_path"] = str(task.db_path) if task.db_path is not None else ""
            payload_dict["promoted_auth_json"] = task.promoted_auth_json
        stdin_payload = json.dumps(payload_dict)
        job_obj = _WindowsJobObject()
        popen_kwargs: dict[str, object] = {}
        if sys.platform == "win32":
            popen_kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
        proc = subprocess.Popen(
            [sys.executable, "-m", "manorax.api.services.worker_runner"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            **popen_kwargs,  # type: ignore[arg-type]
        )
        # worker_runner blocks on sys.stdin.read() before importing/launching Playwright,
        # so Job Object assignment completes before any browser descendant is spawned.
        job_obj.assign(proc)
        with self._state_lock:
            self._active_proc = proc
            self._active_job_obj = job_obj

        self._store.mark_job_running(task.job_id, worker_pid=proc.pid, reservation_id=task.reservation_id)

        try:
            stdout, _stderr = proc.communicate(input=stdin_payload, timeout=self._timeout_seconds)
            if proc.returncode != 0 or not stdout.strip():
                return None, "WORKER_EXECUTION_FAILED", True
            run_result = RunResult.model_validate_json(stdout.strip().splitlines()[-1], strict=True)
            return run_result, None, True
        except subprocess.TimeoutExpired:
            confirmed = self._terminate_process_tree(proc, job_obj)
            return None, ("EXECUTION_TIMEOUT" if confirmed else "TERMINATION_UNCONFIRMED"), confirmed
        finally:
            with self._state_lock:
                self._active_proc = None
                self._active_job_obj = None
            job_obj.close()

    def _process_task(self, task: ExecutionTask) -> None:
        if self._custom_runner is not None:
            self._store.mark_job_running(task.job_id)
            try:
                run_result = self._custom_runner(task)
            except TimeoutError:
                self._store.complete_job_and_release_reservation(
                    job_id=task.job_id,
                    reservation_id=task.reservation_id,
                    job_status="OUTCOME_UNKNOWN",
                    error_code="EXECUTION_TIMEOUT",
                    reservation_status="ORPHANED",
                )
                return
            except Exception:
                self._store.complete_job_and_release_reservation(
                    job_id=task.job_id,
                    reservation_id=task.reservation_id,
                    job_status="FAILED",
                    error_code="WORKER_EXECUTION_FAILED",
                    reservation_status="ORPHANED",
                )
                return
            error_code = run_result.failure_code
            confirmed = True
        else:
            try:
                run_result, error_code, confirmed = self._execute_in_subprocess(task)
            except Exception:
                self._store.complete_job_and_release_reservation(
                    job_id=task.job_id,
                    reservation_id=task.reservation_id,
                    job_status="FAILED",
                    error_code="WORKER_EXECUTION_FAILED",
                    reservation_status="ORPHANED",
                )
                return

        if run_result is None:
            res_status = "ORPHANED" if confirmed else "ORPHANED_LOCKED"
            job_status = "OUTCOME_UNKNOWN" if error_code in {"EXECUTION_TIMEOUT", "TERMINATION_UNCONFIRMED"} else "FAILED"
            self._store.complete_job_and_release_reservation(
                job_id=task.job_id,
                reservation_id=task.reservation_id,
                job_status=job_status,
                error_code=error_code,
                reservation_status=res_status,
            )
            return

        self._store.record_run_result(run_result, task.run_dir)
        if run_result.status == "ACTIONS_COMPLETED":
            terminal_job_status = "COMPLETED"
        elif run_result.status == "OUTCOME_UNKNOWN":
            terminal_job_status = "OUTCOME_UNKNOWN"
        else:
            terminal_job_status = "FAILED"

        self._store.complete_job_and_release_reservation(
            job_id=task.job_id,
            reservation_id=task.reservation_id,
            job_status=terminal_job_status,
            run_id=run_result.run_id,
            error_code=run_result.failure_code,
            reservation_status="COMPLETED",
        )

    def _worker_loop(self) -> None:
        while True:
            task = self._queue.get()
            try:
                if task is None:
                    return
                self._process_task(task)
            finally:
                self._queue.task_done()

    def shutdown(self, timeout: float = 5.0) -> None:
        with self._state_lock:
            if not self._started:
                return
            self._shutting_down = True
            active_proc = self._active_proc
            active_job = self._active_job_obj

        if active_proc is not None and active_proc.poll() is None:
            self._terminate_process_tree(active_proc, active_job)

        # Drain any queued but unstarted tasks conservatively
        while True:
            try:
                queued_task = self._queue.get_nowait()
            except queue.Empty:
                break
            if queued_task is not None:
                self._store.complete_job_and_release_reservation(
                    job_id=queued_task.job_id,
                    reservation_id=queued_task.reservation_id,
                    job_status="FAILED",
                    error_code="WORKER_SHUTDOWN",
                    reservation_status="ORPHANED",
                )
            self._queue.task_done()

        self._queue.put(None)
        if self._thread is not None:
            self._thread.join(timeout=timeout)
        with self._state_lock:
            self._started = False
            self._thread = None
