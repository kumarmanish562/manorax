"""ApplicationOrchestrator coordinating trusted workflow resolution, reservation, and execution."""

from __future__ import annotations

import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import TYPE_CHECKING

from manorax.api.schemas.jobs import ExecutionJobResponse, JobStatusResponse
from manorax.api.schemas.runs import ArtifactSummary, RunDetailResponse, RunListResponse, RunSummary, StepSummary
from manorax.api.services.execution_worker import ExecutionTask, ExecutionWorker, WorkerUnavailableError
from manorax.api.services.workflow_service import WorkflowNotFoundError
from manorax.approval import ApprovalError
from manorax.db_models import ApplicationJobModel, ExecutionRunModel
from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.repair import compute_proposal_hash
from manorax.repair_schemas import RepairProposal
from manorax.schemas import Workflow
from manorax.store import ExecutionBusyError, ManoraxStore, PersistenceConflictError

if TYPE_CHECKING:
    from manorax.api.services.repair_service import ApprovalVault


class ApprovalRequiredError(PermissionError):
    """Raised when a workflow revision requires approval/Option B authorization not yet granted."""


class StaleRevisionError(RuntimeError):
    """Raised when an explicit revision_id no longer matches the workflow's active revision."""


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
        db_path: Path | str | None = None,
        approval_vault: ApprovalVault | None = None,
        policy: RuntimePolicy | None = None,
    ) -> None:
        self._store = store
        self._worker = worker
        self._artifacts_dir = artifacts_dir
        self._db_path = db_path
        self._approval_vault = approval_vault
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

        if revision_id is not None and rev_row.revision_id != wf_row.active_revision_id:
            if workflow.version > 1 or workflow.steps[3].locator.value != "#export-csv":
                raise ApprovalRequiredError(
                    "APPROVAL_REQUIRED: unpromoted or inactive repaired revision execution is not authorized."
                )
            raise StaleRevisionError(
                f"Revision {rev_row.revision_id} is no longer the active revision ({wf_row.active_revision_id})."
            )

        # Option B: Scoped Promoted-Revision Execution Authorization
        if workflow.version > 1 or workflow.steps[3].locator.value != "#export-csv":
            from manorax.authorization import AuthorizationService, PromotedAuthorizationError

            if rev_row.revision_id != wf_row.active_revision_id or rev_row.lifecycle_status != "PROMOTED":
                raise ApprovalRequiredError(
                    "APPROVAL_REQUIRED: unpromoted or inactive repaired revision execution is not authorized."
                )

            job_id = f"job-{uuid.uuid4().hex[:12]}"
            reservation_id = f"res-{uuid.uuid4().hex[:12]}"
            run_id = f"run-{uuid.uuid4().hex[:12]}"
            run_dir = (self._artifacts_dir / run_id).resolve()

            try:
                auth_ctx = AuthorizationService.issue_promoted_reservation_and_job(
                    self._store,
                    workflow_id=workflow_id,
                    job_id=job_id,
                    reservation_id=reservation_id,
                    policy=self._policy,
                )
            except PromotedAuthorizationError as exc:
                raise ApprovalRequiredError(str(exc)) from exc

            task = ExecutionTask(
                job_id=job_id,
                reservation_id=reservation_id,
                run_id=run_id,
                workflow=workflow,
                workflow_hash=wf_hash,
                policy=self._policy,
                run_dir=run_dir,
                db_path=self._db_path,
                promoted_auth_json=auth_ctx.model_dump_json(),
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

        job_id = f"job-{uuid.uuid4().hex[:12]}"
        reservation_id = f"res-{uuid.uuid4().hex[:12]}"
        run_id = f"run-{uuid.uuid4().hex[:12]}"
        run_dir = (self._artifacts_dir / run_id).resolve()

        try:
            self._store.acquire_execution_reservation_and_job(
                job_id=job_id,
                reservation_id=reservation_id,
                workflow_id=workflow_id,
                revision_id=rev_row.revision_id,
                job_type="RUN_WORKFLOW",
                auth_mode="V1_ORIGINAL",
                expected_active_revision_id=rev_row.revision_id if revision_id is not None else None,
            )
        except ExecutionBusyError:
            raise
        except PersistenceConflictError as exc:
            raise StaleRevisionError(str(exc)) from exc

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

    def request_repaired_execution(self, proposal_id: str, approval_id: str) -> ExecutionJobResponse:
        from manorax.api.services.repair_service import ProposalNotFoundError, ProposalStateConflictError

        prop_row = self._store.get_repair_proposal_record(proposal_id)
        if prop_row is None:
            raise ProposalNotFoundError(f"Repair proposal {proposal_id} not found.")

        if prop_row.lifecycle_status == "AWAITING_APPROVAL":
            raise ApprovalRequiredError("Proposal has not been approved.")
        if prop_row.lifecycle_status == "DENIED":
            raise ApprovalError("Proposal has been denied.", failure_code="APPROVAL_DENIED")
        if prop_row.lifecycle_status == "CONSUMED":
            raise ApprovalError("Proposal approval has already been consumed.", failure_code="APPROVAL_REUSED")
        if prop_row.lifecycle_status != "APPROVED":
            raise ProposalStateConflictError(f"Proposal state {prop_row.lifecycle_status} is not executable.")

        proposal = RepairProposal.model_validate_json(prop_row.proposal_json, strict=True)
        if proposal.proposal_hash != compute_proposal_hash(proposal) or proposal.proposal_hash != prop_row.proposal_hash:
            raise ApprovalError("Proposal integrity check failed.", failure_code="APPROVAL_MISMATCH")

        appr_row = self._store.get_approval_record(approval_id)
        if appr_row is None or appr_row.proposal_id != proposal_id:
            raise ApprovalError("Approval does not match proposal.", failure_code="APPROVAL_MISMATCH")
        if appr_row.consumed:
            raise ApprovalError("Approval has already been consumed.", failure_code="APPROVAL_REUSED")
        if appr_row.decision != "APPROVE":
            raise ApprovalError("Approval decision is DENY.", failure_code="APPROVAL_DENIED")

        now_utc = datetime.now(timezone.utc)
        appr_exp = datetime.fromisoformat(appr_row.expires_at.replace("Z", "+00:00"))
        prop_exp = datetime.fromisoformat(proposal.expires_at.replace("Z", "+00:00"))
        if now_utc > appr_exp or now_utc > prop_exp:
            raise ApprovalError("Approval or proposal has expired.", failure_code="APPROVAL_EXPIRED")

        if self._approval_vault is None:
            raise ApprovalError("Approval vault unavailable.", failure_code="APPROVAL_MISMATCH")
        approval_record = self._approval_vault.get(approval_id)
        if approval_record is None or approval_record.proposal_id != proposal_id:
            raise ApprovalError("Approval nonce unavailable (restart or mismatch).", failure_code="APPROVAL_MISMATCH")

        orig_workflow = self._store.get_workflow_revision(prop_row.original_revision_id)
        cand_workflow = self._store.get_workflow_revision(prop_row.candidate_revision_id)
        if compute_workflow_hash(orig_workflow) != proposal.original_workflow_hash:
            raise ApprovalError("Original workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
        cand_hash = compute_workflow_hash(cand_workflow)
        if cand_hash != proposal.candidate_workflow_hash:
            raise ApprovalError("Candidate workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
        if compute_policy_hash(self._policy) != proposal.policy_hash:
            raise ApprovalError("Policy hash mismatch.", failure_code="APPROVAL_MISMATCH")

        job_id = f"job-{uuid.uuid4().hex[:12]}"
        reservation_id = f"res-{uuid.uuid4().hex[:12]}"
        run_id = f"run-{uuid.uuid4().hex[:12]}"
        run_dir = (self._artifacts_dir / run_id).resolve()

        self._store.acquire_execution_reservation_and_job(
            job_id=job_id,
            reservation_id=reservation_id,
            workflow_id=prop_row.workflow_id,
            revision_id=prop_row.candidate_revision_id,
            job_type="RUN_REPAIRED",
            auth_mode="SINGLE_USE_APPROVAL",
            proposal_id=proposal_id,
            approval_id=approval_id,
        )

        task = ExecutionTask(
            job_id=job_id,
            reservation_id=reservation_id,
            run_id=run_id,
            workflow=cand_workflow,
            workflow_hash=cand_hash,
            policy=self._policy,
            run_dir=run_dir,
            db_path=self._db_path,
            repair_approval_json=approval_record.model_dump_json(),
            repair_proposal_json=proposal.model_dump_json(),
            original_workflow_json=orig_workflow.model_dump_json(),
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
            workflow_id=prop_row.workflow_id,
            revision_id=prop_row.candidate_revision_id,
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
