"""Automated tests for bounded subprocess ExecutionWorker, timeouts, cleanup, and startup recovery."""

from __future__ import annotations

import json
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

from manorax.api.services.execution_worker import (
    ExecutionTask,
    ExecutionWorker,
    WorkerUnavailableError,
    is_process_alive,
)
from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import RunResult, RuntimePolicy, StepResult
from manorax.generator import compute_workflow_hash
from manorax.schemas import Workflow
from manorax.store import ManoraxStore

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_wf() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _fake_completed_result(task: ExecutionTask) -> RunResult:
    return RunResult(
        run_id=task.run_id,
        workflow_id=task.workflow.workflow_id,
        workflow_version=task.workflow.version,
        workflow_hash=task.workflow_hash,
        policy_id=task.policy.policy_id,
        policy_hash="0" * 64,
        status="ACTIONS_COMPLETED",
        steps=[
            StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-4", action="download", locator="#export-csv", status="passed", dispatch_state="completed"),
        ],
    )


def test_worker_lifecycle_reservation_retention_and_exception_handling(tmp_path: Path) -> None:
    engine = create_sqlite_engine(tmp_path / "worker.db")
    init_database(engine)
    store = ManoraxStore(engine)
    wf = _load_wf()
    store.save_initial_workflow(wf)
    wf_hash = compute_workflow_hash(wf)
    policy = RuntimePolicy()

    started_evt = threading.Event()
    release_evt = threading.Event()

    def _slow_runner(task: ExecutionTask) -> RunResult:
        started_evt.set()
        release_evt.wait(timeout=5.0)
        return _fake_completed_result(task)

    worker = ExecutionWorker(store, tmp_path / "artifacts", max_queued_jobs=1, custom_runner=_slow_runner)
    worker.start()
    try:
        store.acquire_execution_reservation_and_job(
            job_id="job-w1",
            reservation_id="res-w1",
            workflow_id=wf.workflow_id,
            revision_id="w01-report-download:v1",
        )
        worker.submit(
            ExecutionTask(
                job_id="job-w1",
                reservation_id="res-w1",
                run_id="run-w1",
                workflow=wf,
                workflow_hash=wf_hash,
                policy=policy,
                run_dir=tmp_path / "artifacts" / "run-w1",
            )
        )
        assert started_evt.wait(timeout=3.0)
        # Reservation remains RESERVED while execution is active
        res_active = store.get_reservation("res-w1")
        assert res_active is not None and res_active.status == "RESERVED"

        release_evt.set()
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            job = store.get_job("job-w1")
            if job is not None and job.status == "COMPLETED":
                break
            time.sleep(0.05)
        else:
            raise AssertionError("Job did not complete")

        res_done = store.get_reservation("res-w1")
        assert res_done is not None and res_done.status == "COMPLETED"
        assert store.get_run_record("run-w1") is not None
    finally:
        worker.shutdown()
        engine.dispose()


def test_worker_timeout_terminates_real_subprocess_and_marks_outcome_unknown(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    engine = create_sqlite_engine(tmp_path / "timeout.db")
    init_database(engine)
    store = ManoraxStore(engine)
    wf = _load_wf()
    store.save_initial_workflow(wf)
    wf_hash = compute_workflow_hash(wf)

    # Spawn a real hanging Python child process via worker subprocess hook
    real_popen = subprocess.Popen

    def _hanging_popen(_cmd: list[str], **kwargs: object) -> subprocess.Popen[str]:
        return real_popen(
            [sys.executable, "-c", "import time; time.sleep(30)"],
            **kwargs,  # type: ignore[arg-type]
        )

    monkeypatch.setattr("manorax.api.services.execution_worker.subprocess.Popen", _hanging_popen)

    worker = ExecutionWorker(store, tmp_path / "artifacts", execution_timeout_seconds=0.5, max_queued_jobs=1)
    worker.start()
    try:
        store.acquire_execution_reservation_and_job(
            job_id="job-to",
            reservation_id="res-to",
            workflow_id=wf.workflow_id,
            revision_id="w01-report-download:v1",
        )
        worker.submit(
            ExecutionTask(
                job_id="job-to",
                reservation_id="res-to",
                run_id="run-to",
                workflow=wf,
                workflow_hash=wf_hash,
                policy=RuntimePolicy(),
                run_dir=tmp_path / "artifacts" / "run-to",
            )
        )
        deadline = time.monotonic() + 8.0
        while time.monotonic() < deadline:
            job = store.get_job("job-to")
            if job is not None and job.status == "OUTCOME_UNKNOWN":
                break
            time.sleep(0.05)
        else:
            raise AssertionError("Timed-out job did not transition to OUTCOME_UNKNOWN")

        job = store.get_job("job-to")
        res = store.get_reservation("res-to")
        assert job is not None and job.error_code == "EXECUTION_TIMEOUT"
        assert res is not None and res.status == "ORPHANED"
        assert res.worker_pid is not None and not is_process_alive(res.worker_pid)
        # No fabricated run record on timeout
        assert store.get_run_record("run-to") is None
    finally:
        worker.shutdown()
        engine.dispose()


def test_startup_recovery_handles_queued_running_and_live_pid(tmp_path: Path) -> None:
    engine = create_sqlite_engine(tmp_path / "recover.db")
    init_database(engine)
    store = ManoraxStore(engine)
    wf = _load_wf()
    store.save_initial_workflow(wf)

    # Case 1: QUEUED without PID -> FAILED / ORPHANED
    store.acquire_execution_reservation_and_job(
        job_id="job-q",
        reservation_id="res-q",
        workflow_id=wf.workflow_id,
        revision_id="w01-report-download:v1",
    )
    recovered = store.recover_interrupted_jobs_and_reservations(is_pid_alive=lambda _pid: False)
    assert recovered >= 1
    job_q = store.get_job("job-q")
    res_q = store.get_reservation("res-q")
    assert job_q is not None and job_q.status == "FAILED" and job_q.error_code == "INTERRUPTED_BEFORE_START"
    assert res_q is not None and res_q.status == "ORPHANED"

    # Case 2: RUNNING with live PID -> OUTCOME_UNKNOWN / ORPHANED_LOCKED (fail closed)
    store.acquire_execution_reservation_and_job(
        job_id="job-r",
        reservation_id="res-r",
        workflow_id=wf.workflow_id,
        revision_id="w01-report-download:v1",
    )
    store.mark_job_running("job-r", worker_pid=99999, reservation_id="res-r")
    store.recover_interrupted_jobs_and_reservations(is_pid_alive=lambda pid: pid == 99999)
    job_r = store.get_job("job-r")
    res_r = store.get_reservation("res-r")
    assert job_r is not None and job_r.status == "OUTCOME_UNKNOWN"
    assert res_r is not None and res_r.status == "ORPHANED_LOCKED"

    # Submit when worker is not started raises WorkerUnavailableError
    worker = ExecutionWorker(store, tmp_path / "artifacts")
    with pytest.raises(WorkerUnavailableError):
        worker.submit(
            ExecutionTask(
                job_id="x",
                reservation_id="y",
                run_id="z",
                workflow=wf,
                workflow_hash="0" * 64,
                policy=RuntimePolicy(),
                run_dir=tmp_path / "artifacts" / "z",
            )
        )
    engine.dispose()
