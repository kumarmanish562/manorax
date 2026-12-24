"""Application service orchestrating independent CSV outcome verification."""

from __future__ import annotations

from pathlib import Path

from manorax.api.schemas.verification import VerificationDetailResponse
from manorax.api.services.orchestrator import RunNotFoundError
from manorax.execution_schemas import RuntimePolicy
from manorax.repair_schemas import ApprovalRecord, RepairProposal
from manorax.store import ManoraxStore
from manorax.verification_schemas import W01_OUTCOME_SPEC, OutcomeSpecification, VerificationResult
from manorax.verifier import verify_run_outcome


class VerificationNotFoundError(LookupError):
    """Raised when no verification record exists for a run."""


def _to_detail(ver: VerificationResult) -> VerificationDetailResponse:
    return VerificationDetailResponse(
        verification_id=ver.verification_id,
        run_id=ver.run_id,
        workflow_id=ver.workflow_id,
        workflow_version=ver.workflow_version,
        workflow_hash=ver.workflow_hash,
        policy_id=ver.policy_id,
        policy_hash=ver.policy_hash,
        outcome_spec_id=ver.outcome_spec_id,
        outcome_spec_version=ver.outcome_spec_version,
        outcome_spec_hash=ver.outcome_spec_hash,
        artifact_id=ver.artifact_id,
        artifact_relative_path=ver.artifact_relative_path,
        artifact_size_bytes=ver.artifact_size_bytes,
        artifact_sha256=ver.artifact_sha256,
        repair_proposal_id=ver.repair_proposal_id,
        approval_id=ver.approval_id,
        promotion_eligible=ver.promotion_eligible,
        status=ver.status,
        failure_code=ver.failure_code,
        failure_reason=ver.failure_reason,
        expected_row_count=ver.expected_row_count,
        observed_row_count=ver.observed_row_count,
        expected_total_amount=ver.expected_total_amount,
        observed_total_amount=ver.observed_total_amount,
        checks=ver.checks,
        verified_at=ver.verified_at,
    )


class VerificationService:
    """Stateless verification service delegating to manorax.verifier and ManoraxStore."""

    def __init__(
        self,
        store: ManoraxStore,
        artifacts_dir: Path,
        *,
        policy: RuntimePolicy | None = None,
        outcome_spec: OutcomeSpecification = W01_OUTCOME_SPEC,
    ) -> None:
        self._store = store
        self._artifacts_dir = artifacts_dir
        self._policy = policy if policy is not None else RuntimePolicy()
        self._outcome_spec = outcome_spec

    def verify_run(self, run_id: str) -> tuple[VerificationDetailResponse, bool]:
        run_row = self._store.get_run_record(run_id)
        if run_row is None:
            raise RunNotFoundError(f"Run {run_id} not found.")

        existing = self._store.get_verification_by_run(run_id)
        if existing is not None:
            parsed = VerificationResult.model_validate_json(existing.verification_json, strict=True)
            return _to_detail(parsed), False

        reg = self._store.run_registry.get(run_id)
        if reg is None:
            raise RunNotFoundError(f"Run {run_id} not found in trusted registry.")
        run_result, run_dir = reg

        workflow = self._store.get_workflow_revision(run_row.revision_id)

        repair_proposal: RepairProposal | None = None
        repair_approval: ApprovalRecord | None = None
        if run_result.repair_proposal_id is not None:
            prop_row = self._store.get_repair_proposal_record(run_result.repair_proposal_id)
            if prop_row is not None:
                repair_proposal = RepairProposal.model_validate_json(prop_row.proposal_json, strict=True)
        if run_result.approval_id is not None:
            appr_row = self._store.get_approval_record(run_result.approval_id)
            if appr_row is not None:
                repair_approval = ApprovalRecord(
                    approval_id=appr_row.approval_id,
                    proposal_id=appr_row.proposal_id,
                    proposal_hash=appr_row.proposal_hash,
                    failed_run_id=appr_row.failed_run_id,
                    original_workflow_hash=appr_row.original_workflow_hash,
                    candidate_workflow_hash=appr_row.candidate_workflow_hash,
                    policy_hash=appr_row.policy_hash,
                    intended_origin=appr_row.intended_origin,
                    proposed_locator=appr_row.proposed_locator,
                    decision=appr_row.decision,  # type: ignore[arg-type]
                    decided_at=appr_row.decided_at,
                    expires_at=appr_row.expires_at,
                    nonce="redacted-server-side",
                )

        # Containment check: if run_dir escapes artifacts_dir, verify_run_outcome must still fail closed
        safe_run_dir = run_dir
        if not run_dir.resolve().is_relative_to(self._artifacts_dir.resolve()):
            safe_run_dir = self._artifacts_dir.resolve() / "__outside_root_rejected__"

        ver_result = verify_run_outcome(
            run_result,
            workflow=workflow,
            policy=self._policy,
            run_dir=safe_run_dir,
            outcome_spec=self._outcome_spec,
            run_registry=self._store.run_registry,
            repair_proposal=repair_proposal,
            repair_approval=repair_approval,
        )
        self._store.save_verification_result(ver_result)
        return _to_detail(ver_result), True

    def get_verification_for_run(self, run_id: str) -> VerificationDetailResponse:
        row = self._store.get_verification_by_run(run_id)
        if row is None:
            raise VerificationNotFoundError(f"Verification for run {run_id} not found.")
        parsed = VerificationResult.model_validate_json(row.verification_json, strict=True)
        return _to_detail(parsed)
