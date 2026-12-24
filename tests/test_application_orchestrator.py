"""Automated tests for ApplicationOrchestrator, concurrency, queue failure, and real Playwright execution."""

from __future__ import annotations

import json
import socket
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest
import uvicorn

from fixture.app import create_app as create_fixture_app

from manorax.api.services.execution_worker import ExecutionTask, ExecutionWorker, WorkerUnavailableError
from manorax.api.services.orchestrator import ApplicationOrchestrator, ApprovalRequiredError
from manorax.api.services.workflow_service import WorkflowNotFoundError
from manorax.database import create_sqlite_engine, init_database
from manorax.db_models import WorkflowRevisionModel
from manorax.execution_schemas import RunResult, RuntimePolicy, StepResult
from manorax.generator import canonical_workflow_json, compute_workflow_hash
from manorax.repair import build_repaired_candidate_workflow
from manorax.schemas import Workflow
from manorax.store import ExecutionBusyError, ManoraxStore

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_wf() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def test_orchestrator_conflict_queue_rollback_and_approval_boundary(tmp_path: Path) -> None:
    engine = create_sqlite_engine(tmp_path / "orch.db")
    init_database(engine)
    store = ManoraxStore(engine)
    wf = _load_wf()
    store.save_initial_workflow(wf)

    started = threading.Event()
    release = threading.Event()

    def _blocking_runner(task: ExecutionTask) -> RunResult:
        started.set()
        release.wait(timeout=5.0)
        return RunResult(
            run_id=task.run_id,
            workflow_id=task.workflow.workflow_id,
            workflow_version=task.workflow.version,
            workflow_hash=task.workflow_hash,
            policy_id=task.policy.policy_id,
            policy_hash="0" * 64,
            status="ACTIONS_COMPLETED",
            steps=[StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed")],
        )

    worker = ExecutionWorker(store, tmp_path / "artifacts", custom_runner=_blocking_runner)
    worker.start()
    orch = ApplicationOrchestrator(store, worker, tmp_path / "artifacts")
    try:
        accepted = orch.request_execution(wf.workflow_id)
        assert accepted.status == "QUEUED"
        assert started.wait(timeout=3.0)

        # Second concurrent request rejected with ExecutionBusyError
        with pytest.raises(ExecutionBusyError):
            orch.request_execution(wf.workflow_id)

        release.set()
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            if orch.get_job_status(accepted.job_id).status == "COMPLETED":
                break
            time.sleep(0.05)
        else:
            raise AssertionError("Orchestrator job did not complete")
    finally:
        worker.shutdown()

    # Queue insertion failure cleans up reservation and marks job FAILED
    with pytest.raises(WorkerUnavailableError):
        orch.request_execution(wf.workflow_id)

    # Approval boundary: v2 candidate workflow cannot be executed via orchestrator
    cand = build_repaired_candidate_workflow(wf, "#download-report")
    with store.session_factory() as s:
        s.add(
            WorkflowRevisionModel(
                revision_id="w01-report-download:v2",
                workflow_id=wf.workflow_id,
                version=2,
                workflow_hash=compute_workflow_hash(cand),
                parent_revision_id="w01-report-download:v1",
                repair_proposal_id=None,
                lifecycle_status="PROPOSED",
                workflow_json=canonical_workflow_json(cand),
                created_at="2026-12-23T00:00:00Z",
            )
        )
        s.commit()

    with pytest.raises(ApprovalRequiredError):
        orch.request_execution(wf.workflow_id, revision_id="w01-report-download:v2")

    with pytest.raises(WorkflowNotFoundError):
        orch.request_execution("missing-wf")

    engine.dispose()


@contextmanager
def _run_fixture_8765(default_variant: str = "v1") -> Iterator[str]:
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
        yield "http://127.0.0.1:8765"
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


def test_real_playwright_v1_success_via_orchestrator(tmp_path: Path) -> None:
    with _run_fixture_8765("v1"):
        engine = create_sqlite_engine(tmp_path / "orch_v1.db")
        init_database(engine)
        store = ManoraxStore(engine)
        wf = _load_wf()
        store.save_initial_workflow(wf)

        worker = ExecutionWorker(store, tmp_path / "artifacts", execution_timeout_seconds=25)
        worker.start()
        orch = ApplicationOrchestrator(store, worker, tmp_path / "artifacts")
        try:
            accepted = orch.request_execution(wf.workflow_id)
            deadline = time.monotonic() + 25.0
            while time.monotonic() < deadline:
                job = orch.get_job_status(accepted.job_id)
                if job.status in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
                    break
                time.sleep(0.1)
            else:
                raise AssertionError("Real Playwright V1 job did not finish")
            assert job.status == "COMPLETED"
            assert job.run_id is not None
            detail = orch.get_run_detail(job.run_id)
            assert detail.status == "ACTIONS_COMPLETED"
            assert len(detail.artifacts) == 1
        finally:
            worker.shutdown()
            engine.dispose()


def test_real_playwright_v2_failure_via_orchestrator(tmp_path: Path) -> None:
    with _run_fixture_8765("v2"):
        engine = create_sqlite_engine(tmp_path / "orch_v2.db")
        init_database(engine)
        store = ManoraxStore(engine)
        wf = _load_wf()
        store.save_initial_workflow(wf)

        worker = ExecutionWorker(store, tmp_path / "artifacts", execution_timeout_seconds=25)
        worker.start()
        orch = ApplicationOrchestrator(store, worker, tmp_path / "artifacts")
        try:
            accepted = orch.request_execution(wf.workflow_id)
            deadline = time.monotonic() + 25.0
            while time.monotonic() < deadline:
                job = orch.get_job_status(accepted.job_id)
                if job.status in {"COMPLETED", "FAILED", "OUTCOME_UNKNOWN"}:
                    break
                time.sleep(0.1)
            else:
                raise AssertionError("Real Playwright V2 job did not finish")
            assert job.status == "FAILED"
            assert job.run_id is not None
            detail = orch.get_run_detail(job.run_id)
            assert detail.status == "FAILED"
            assert detail.failure_code == "LOCATOR_NOT_FOUND"
            assert detail.repair_eligible is True
        finally:
            worker.shutdown()
            engine.dispose()
