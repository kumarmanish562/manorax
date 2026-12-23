"""ApplicationOrchestrator coordinating trusted workflow resolution, reservation, and execution."""

from __future__ import annotations

import uuid
from pathlib import Path

from manorax.api.schemas.jobs import ExecutionJobResponse, JobStatusResponse
from manorax.api.schemas.runs import ArtifactSummary, RunDetailResponse, RunListResponse, RunSummary, StepSummary
from manorax.api.services.execution_worker import ExecutionTask, ExecutionWorker, WorkerUnavailableError
from manorax.api.services.workflow_service import WorkflowNotFoundError
from manorax.db_models import ApplicationJobModel, ExecutionRunModel
from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.generator import compute_workflow_hash
from manorax.schemas import Workflow
from manorax.store import ManoraxStore


class ApprovalRequiredError(PermissionError):
    """Raised when a workflow revision requires approval/Option B authorization not yet granted."""


class RunNotFoundError(LookupError):
    """Raised when a requested run or job does not exist."""


class ApplicationOrchestrator:
    """Stateless request coordinator between FastAPI routes, ManoraxStore, and ExecutionWorker."""

    def __init__(
        self,
        store: ManoraxStore,
        worker: ExecutionWorker,
        artifacts_dir: Path,
        *,
        policy: RuntimePolicy | None = None,
    ) -> None:
        self._store = store
        self._worker = worker
        self._artifacts_dir = artifacts_dir
        self._policy = policy if policy is not None else RuntimePolicy()

    def request_execution(self, workflow_id: str, revision_id: str | None = None) -> ExecutionJobResponse:
        wf_record = self._store.get_workflow_record(workflow_id)
        if wf_record is None:
            raise WorkflowNotFoundError(f"Workflow {workflow_id} not found.")
        wf_row, active_rev = wf_record

        target_rev_id = revision_id if revision_id is not None else wf_row.active_revision_id
        if target_rev_id is None:
            raise WorkflowNotFoundError(f"No active revision for workflow {workflow_id}.")
        rev_row = self._store.get_revision_record(workflow_id, target_rev_id)
        if rev_row is None:
            raise WorkflowNotFoundError(f"Revision {target_rev_id} not found for workflow {workflow_id}.")

        workflow = Workflow.model_validate_json(rev_row.workflow_json, strict=True)
        wf_hash = compute_workflow_hash(workflow)
        if wf_hash != rev_row.workflow_hash:
            raise ValueError("Persisted workflow hash integrity mismatch.")

        # Preserve APPROVAL_REQUIRED boundary before BUILD-005/007
        if workflow.version > 1 or workflow.steps[3].locator.value != "#export-csv":
            raise ApprovalRequiredError("APPROVAL_REQUIRED: repaired or promoted revision execution is not authorized.")

        job_id = f"job-{uuid.uuid4().hex[:12]}"
        reservation_id = f"res-{uuid.uuid4().hex[:12]}"
        run_id = f"run-{uuid.uuid4().hex[:12]}"
        run_dir = (self._artifacts_dir / run_id).resolve()

        self._store.acquire_execution_reservation_and_job(
            job_id=job_id,
            reservation_id=reservation_id,
            workflow_id=workflow_id,
            revision_id=rev_row.revision_id,
            job_type="RUN_WORKFLOW",
            auth_mode="V1_ORIGINAL",
        )

        task = ExecutionTask(
            job_id=job_id,
            reservation_id=reservation_id,
            run_id=run_id,
            workflow=workflow,
            workflow_hash=wf_hash,
            policy=self._policy,
            run_dir=run_dir,
        )
        try:
            self._worker.submit(task)
        except WorkerUnavailableError:
            self._store.complete_job_and_release_reservation(
                job_id=job_id,
                reservation_id=reservation_id,
                job_status="FAILED",
                error_code="QUEUE_UNAVAILABLE",
                reservation_status="ORPHANED",
            )
            raise

        return ExecutionJobResponse(
            job_id=job_id,
            status="QUEUED",
            workflow_id=workflow_id,
            revision_id=rev_row.revision_id,
        )

    def get_job_status(self, job_id: str) -> JobStatusResponse:
        job: ApplicationJobModel | None = self._store.get_job(job_id)
        if job is None:
            raise RunNotFoundError(f"Job {job_id} not found.")
        return JobStatusResponse(
            job_id=job.job_id,
            job_type=job.job_type,
            workflow_id=job.workflow_id,
            revision_id=job.revision_id,
            run_id=job.run_id,
            status=job.status,
            error_code=job.error_code,
            created_at=job.created_at,
            updated_at=job.updated_at,
        )

    def list_runs(self, *, workflow_id: str | None, limit: int, offset: int) -> RunListResponse:
        rows, total = self._store.list_runs(workflow_id=workflow_id, limit=limit, offset=offset)
        items = [
            RunSummary(
                run_id=r.run_id,
                workflow_id=r.workflow_id,
                revision_id=r.revision_id,
                status=r.status,
                failed_step_id=r.failed_step_id,
                failure_code=r.failure_code,
                created_at=r.created_at,
            )
            for r in rows
        ]
        return RunListResponse(items=items, total=total, limit=limit, offset=offset)

    def get_run_detail(self, run_id: str) -> RunDetailResponse:
        row: ExecutionRunModel | None = self._store.get_run_record(run_id)
        if row is None:
            raise RunNotFoundError(f"Run {run_id} not found.")
        run_result = RunResult.model_validate_json(row.run_result_json, strict=True)
        return RunDetailResponse(
            run_id=row.run_id,
            workflow_id=row.workflow_id,
            revision_id=row.revision_id,
            workflow_version=run_result.workflow_version,
            workflow_hash=row.workflow_hash,
            policy_id=row.policy_id,
            status=run_result.status,
            failed_step_id=run_result.failed_step_id,
            failure_code=run_result.failure_code,
            steps=[
                StepSummary(
                    step_id=s.step_id,
                    action=s.action,
                    locator=s.locator,
                    status=s.status,
                    dispatch_state=s.dispatch_state,
                    failure_code=s.failure_code,
                    reason=s.reason,
                )
                for s in run_result.steps
            ],
            artifacts=[
                ArtifactSummary(
                    artifact_id=a.artifact_id,
                    relative_path=a.relative_path,
                    size_bytes=a.size_bytes,
                    sha256=a.sha256,
                )
                for a in run_result.artifacts
            ],
            repair_eligible=run_result.repair_eligible,
            repair_ineligibility_reason=run_result.repair_ineligibility_reason,
            created_at=row.created_at,
        )
