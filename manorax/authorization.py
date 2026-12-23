"""Option B (DEC-002-01 / COR-003-03) scoped promoted-revision execution authorization service."""

from __future__ import annotations

import hashlib
import hmac
import secrets
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from sqlalchemy import select, text, update

from manorax.authorization_schemas import PromotedExecutionAuthContext
from manorax.database import session_scope
from manorax.db_models import (
    ApplicationJobModel,
    ApprovalModel,
    ArtifactModel,
    ExecutionReservationModel,
    ExecutionRunModel,
    RepairProposalModel,
    VerificationResultModel,
    WorkflowModel,
    WorkflowRevisionModel,
)
from manorax.execution_schemas import FailureCode, RuntimePolicy
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.repair import compute_proposal_hash
from manorax.repair_schemas import RepairProposal
from manorax.schemas import Workflow
from manorax.store import ExecutionBusyError, ManoraxStore, _append_audit, _utc_now_str
from manorax.verification_schemas import W01_OUTCOME_SPEC, OutcomeSpecification


class PromotedAuthorizationError(PermissionError):
    """Raised when promoted-revision authorization provenance, binding, or claim fails."""

    def __init__(self, message: str, *, failure_code: FailureCode = "APPROVAL_REQUIRED") -> None:
        super().__init__(message)
        self.failure_code: FailureCode = failure_code


@dataclass(frozen=True)
class PromotedProvenanceSnapshot:
    """Validated provenance chain for an active PROMOTED revision."""

    workflow_id: str
    revision_id: str
    workflow: Workflow
    workflow_hash: str
    repair_proposal_id: str
    historical_approval_id: str
    verification_id: str


def _token_digest(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def _validate_outcome_spec_on_workflow(workflow: Workflow, outcome_spec: OutcomeSpecification) -> None:
    ver = workflow.verification
    if (
        ver.fixture_id != outcome_spec.spec_id
        or ver.expected_filename != outcome_spec.expected_filename
        or tuple(ver.expected_headers) != outcome_spec.expected_headers
        or ver.expected_row_count != outcome_spec.expected_row_count
        or ver.expected_period != outcome_spec.expected_period
        or ver.expected_category != outcome_spec.expected_category
        or str(ver.expected_total_amount) != str(outcome_spec.expected_total_amount)
    ):
        raise PromotedAuthorizationError(
            "Workflow outcome specification does not match trusted outcome specification.",
            failure_code="APPROVAL_MISMATCH",
        )


def _validate_provenance_in_session(
    session: object,
    *,
    workflow_id: str,
    policy: RuntimePolicy,
    outcome_spec: OutcomeSpecification,
) -> PromotedProvenanceSnapshot:
    expected_pol_hash = compute_policy_hash(policy)
    expected_spec_hash = outcome_spec.canonical_hash()

    wf = session.get(WorkflowModel, workflow_id)  # type: ignore[attr-defined]
    if wf is None or wf.active_revision_id is None:
        raise PromotedAuthorizationError("Workflow or active revision not found.", failure_code="APPROVAL_REQUIRED")

    cand_rev = session.get(WorkflowRevisionModel, wf.active_revision_id)  # type: ignore[attr-defined]
    if cand_rev is None or cand_rev.workflow_id != workflow_id:
        raise PromotedAuthorizationError("Active revision missing or workflow mismatch.", failure_code="APPROVAL_REQUIRED")
    if cand_rev.lifecycle_status != "PROMOTED" or cand_rev.version <= 1:
        raise PromotedAuthorizationError("Active revision is not an eligible PROMOTED revision.", failure_code="APPROVAL_REQUIRED")

    workflow = Workflow.model_validate_json(cand_rev.workflow_json, strict=True)
    cand_hash = compute_workflow_hash(workflow)
    if cand_hash != cand_rev.workflow_hash:
        raise PromotedAuthorizationError("Promoted workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
    _validate_outcome_spec_on_workflow(workflow, outcome_spec)

    if cand_rev.parent_revision_id is None or cand_rev.repair_proposal_id is None:
        raise PromotedAuthorizationError("Promoted revision lacks parent or proposal provenance.", failure_code="APPROVAL_REQUIRED")

    orig_rev = session.get(WorkflowRevisionModel, cand_rev.parent_revision_id)  # type: ignore[attr-defined]
    if orig_rev is None or orig_rev.workflow_id != workflow_id:
        raise PromotedAuthorizationError("Original parent revision provenance missing.", failure_code="APPROVAL_REQUIRED")
    orig_workflow = Workflow.model_validate_json(orig_rev.workflow_json, strict=True)
    if compute_workflow_hash(orig_workflow) != orig_rev.workflow_hash:
        raise PromotedAuthorizationError("Original parent workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")

    prop_row = session.get(RepairProposalModel, cand_rev.repair_proposal_id)  # type: ignore[attr-defined]
    if prop_row is None or prop_row.workflow_id != workflow_id:
        raise PromotedAuthorizationError("Repair proposal provenance missing.", failure_code="APPROVAL_REQUIRED")
    proposal = RepairProposal.model_validate_json(prop_row.proposal_json, strict=True)
    if proposal.proposal_hash != compute_proposal_hash(proposal) or proposal.proposal_hash != prop_row.proposal_hash:
        raise PromotedAuthorizationError("Repair proposal integrity check failed.", failure_code="APPROVAL_MISMATCH")
    if proposal.original_workflow_hash != orig_rev.workflow_hash or proposal.candidate_workflow_hash != cand_hash:
        raise PromotedAuthorizationError("Repair proposal workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
    if proposal.policy_id != policy.policy_id or proposal.policy_hash != expected_pol_hash:
        raise PromotedAuthorizationError("Current execution policy does not match promoted proposal policy.", failure_code="APPROVAL_MISMATCH")
    if proposal.proposed_locator != workflow.steps[3].locator.value:
        raise PromotedAuthorizationError("Promoted locator does not match repair proposal.", failure_code="APPROVAL_MISMATCH")
    if workflow.steps[3].locator.value not in policy.repair_allowed_locators:
        raise PromotedAuthorizationError("Promoted locator is not permitted by current policy.", failure_code="POLICY_VIOLATION")

    ver_stmt = (
        select(VerificationResultModel)
        .where(
            VerificationResultModel.workflow_id == workflow_id,
            VerificationResultModel.revision_id == cand_rev.revision_id,
            VerificationResultModel.status == "VERIFIED",
            VerificationResultModel.promotion_eligible.is_(True),
        )
        .order_by(VerificationResultModel.verified_at.desc(), VerificationResultModel.verification_id.asc())
    )
    ver_row = session.scalar(ver_stmt)  # type: ignore[attr-defined]
    if ver_row is None:
        raise PromotedAuthorizationError("Promoted revision lacks VERIFIED provenance.", failure_code="APPROVAL_REQUIRED")
    if ver_row.workflow_hash != cand_hash or ver_row.policy_hash != expected_pol_hash or ver_row.outcome_spec_hash != expected_spec_hash:
        raise PromotedAuthorizationError("Verification provenance hash mismatch.", failure_code="APPROVAL_MISMATCH")

    run_row = session.get(ExecutionRunModel, ver_row.run_id)  # type: ignore[attr-defined]
    if run_row is None or run_row.status != "ACTIONS_COMPLETED" or run_row.repair_proposal_id != proposal.proposal_id or run_row.approval_id is None:
        raise PromotedAuthorizationError("Verified repaired run provenance missing.", failure_code="APPROVAL_REQUIRED")

    appr_row = session.get(ApprovalModel, run_row.approval_id)  # type: ignore[attr-defined]
    if appr_row is None or appr_row.decision != "APPROVE" or not appr_row.consumed:
        raise PromotedAuthorizationError("Historical consumed APPROVE record missing.", failure_code="APPROVAL_REQUIRED")
    if appr_row.proposal_id != proposal.proposal_id or appr_row.proposal_hash != proposal.proposal_hash:
        raise PromotedAuthorizationError("Historical approval proposal binding mismatch.", failure_code="APPROVAL_MISMATCH")

    art_row = session.scalar(  # type: ignore[attr-defined]
        select(ArtifactModel).where(ArtifactModel.run_id == run_row.run_id, ArtifactModel.artifact_id == "report")
    )
    if art_row is None or art_row.sha256 != ver_row.artifact_sha256:
        raise PromotedAuthorizationError("Verified artifact provenance mismatch.", failure_code="APPROVAL_MISMATCH")

    return PromotedProvenanceSnapshot(
        workflow_id=workflow_id,
        revision_id=cand_rev.revision_id,
        workflow=workflow,
        workflow_hash=cand_hash,
        repair_proposal_id=proposal.proposal_id,
        historical_approval_id=appr_row.approval_id,
        verification_id=ver_row.verification_id,
    )


class AuthorizationService:
    """Trusted server-side Option B authorization issuer and executor validator."""

    @staticmethod
    def issue_promoted_reservation_and_job(
        store: ManoraxStore,
        *,
        workflow_id: str,
        job_id: str,
        reservation_id: str,
        policy: RuntimePolicy,
        outcome_spec: OutcomeSpecification = W01_OUTCOME_SPEC,
        ttl_seconds: int = 60,
        now_utc: datetime | None = None,
    ) -> PromotedExecutionAuthContext:
        """Atomically validate Option B provenance, reserve 1 execution slot, and issue a request-bound token."""
        current_dt = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
        now_str = _utc_now_str(current_dt)
        expires_str = _utc_now_str(current_dt + timedelta(seconds=ttl_seconds))
        request_token = secrets.token_urlsafe(24)
        digest = _token_digest(request_token)
        auth_id = f"auth-{uuid.uuid4().hex[:12]}"

        with session_scope(store.session_factory) as session:
            session.execute(text("BEGIN IMMEDIATE"))
            active_res = session.scalar(
                select(ExecutionReservationModel).where(
                    ExecutionReservationModel.status.in_(("RESERVED", "ORPHANED_LOCKED"))
                )
            )
            if active_res is not None:
                raise ExecutionBusyError("An execution reservation is already active or locked.")

            snap = _validate_provenance_in_session(
                session,
                workflow_id=workflow_id,
                policy=policy,
                outcome_spec=outcome_spec,
            )

            job = ApplicationJobModel(
                job_id=job_id,
                job_type="RUN_PROMOTED",
                workflow_id=workflow_id,
                revision_id=snap.revision_id,
                run_id=None,
                proposal_id=snap.repair_proposal_id,
                status="QUEUED",
                error_code=None,
                created_at=now_str,
                updated_at=now_str,
            )
            session.add(job)
            session.flush()

            reservation = ExecutionReservationModel(
                reservation_id=reservation_id,
                workflow_id=workflow_id,
                revision_id=snap.revision_id,
                job_id=job_id,
                auth_mode="PROMOTED_OPTION_B",
                approval_id=snap.historical_approval_id,
                auth_token_digest=digest,
                consumed=False,
                worker_pid=None,
                status="RESERVED",
                created_at=now_str,
                expires_at=expires_str,
            )
            session.add(reservation)
            _append_audit(
                session,
                "PROMOTED_AUTHORIZATION_ISSUED",
                workflow_id=workflow_id,
                revision_id=snap.revision_id,
                proposal_id=snap.repair_proposal_id,
                approval_id=snap.historical_approval_id,
                verification_id=snap.verification_id,
                detail={"job_id": job_id, "reservation_id": reservation_id, "authorization_mode": "PROMOTED_REVISION"},
                now_utc=current_dt,
            )

            return PromotedExecutionAuthContext(
                authorization_id=auth_id,
                reservation_id=reservation_id,
                job_id=job_id,
                workflow_id=workflow_id,
                revision_id=snap.revision_id,
                workflow_hash=snap.workflow_hash,
                policy_id=policy.policy_id,
                policy_hash=compute_policy_hash(policy),
                outcome_spec_id=outcome_spec.spec_id,
                outcome_spec_hash=outcome_spec.canonical_hash(),
                request_auth_token=request_token,
                repair_proposal_id=snap.repair_proposal_id,
                historical_approval_id=snap.historical_approval_id,
                verification_id=snap.verification_id,
            )

    @staticmethod
    def consume_promoted_authorization(
        store: ManoraxStore,
        auth_ctx: PromotedExecutionAuthContext,
        *,
        workflow: Workflow,
        policy: RuntimePolicy,
        outcome_spec: OutcomeSpecification = W01_OUTCOME_SPEC,
        now_utc: datetime | None = None,
    ) -> PromotedExecutionAuthContext:
        """Atomically revalidate and claim a request-bound Option B authorization before browser launch."""
        current_dt = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
        wf_hash = compute_workflow_hash(workflow)
        pol_hash = compute_policy_hash(policy)
        spec_hash = outcome_spec.canonical_hash()
        expected_digest = _token_digest(auth_ctx.request_auth_token)

        if auth_ctx.workflow_id != workflow.workflow_id or auth_ctx.workflow_hash != wf_hash:
            raise PromotedAuthorizationError("Workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
        if auth_ctx.policy_id != policy.policy_id or auth_ctx.policy_hash != pol_hash:
            raise PromotedAuthorizationError("Policy hash mismatch.", failure_code="APPROVAL_MISMATCH")
        if auth_ctx.outcome_spec_id != outcome_spec.spec_id or auth_ctx.outcome_spec_hash != spec_hash:
            raise PromotedAuthorizationError("Outcome specification mismatch.", failure_code="APPROVAL_MISMATCH")
        _validate_outcome_spec_on_workflow(workflow, outcome_spec)

        with session_scope(store.session_factory) as session:
            session.execute(text("BEGIN IMMEDIATE"))
            res = session.get(ExecutionReservationModel, auth_ctx.reservation_id)
            if res is None or res.auth_mode != "PROMOTED_OPTION_B":
                raise PromotedAuthorizationError("Promoted reservation not found.", failure_code="APPROVAL_REQUIRED")
            if res.job_id != auth_ctx.job_id or res.workflow_id != workflow.workflow_id or res.revision_id != auth_ctx.revision_id:
                raise PromotedAuthorizationError("Reservation job/workflow/revision binding mismatch.", failure_code="APPROVAL_MISMATCH")
            if res.consumed:
                raise PromotedAuthorizationError("Promoted execution authorization already consumed.", failure_code="APPROVAL_REUSED")
            if res.status != "RESERVED":
                raise PromotedAuthorizationError(f"Reservation status {res.status} is not executable.", failure_code="APPROVAL_REQUIRED")
            if res.auth_token_digest is None or not hmac.compare_digest(res.auth_token_digest, expected_digest):
                raise PromotedAuthorizationError("Promoted authorization token mismatch.", failure_code="APPROVAL_MISMATCH")

            expires_dt = datetime.fromisoformat(res.expires_at.replace("Z", "+00:00"))
            if current_dt > expires_dt:
                raise PromotedAuthorizationError("Promoted authorization reservation expired.", failure_code="APPROVAL_EXPIRED")

            snap = _validate_provenance_in_session(
                session,
                workflow_id=workflow.workflow_id,
                policy=policy,
                outcome_spec=outcome_spec,
            )
            if (
                snap.revision_id != auth_ctx.revision_id
                or snap.workflow_hash != wf_hash
                or snap.repair_proposal_id != auth_ctx.repair_proposal_id
                or snap.historical_approval_id != auth_ctx.historical_approval_id
                or snap.verification_id != auth_ctx.verification_id
            ):
                raise PromotedAuthorizationError("Active promoted provenance changed.", failure_code="APPROVAL_MISMATCH")

            upd = session.execute(
                update(ExecutionReservationModel)
                .where(
                    ExecutionReservationModel.reservation_id == auth_ctx.reservation_id,
                    ExecutionReservationModel.consumed.is_(False),
                    ExecutionReservationModel.status == "RESERVED",
                    ExecutionReservationModel.auth_token_digest == expected_digest,
                )
                .values(consumed=True)
            )
            if upd.rowcount != 1:
                raise PromotedAuthorizationError("Promoted authorization already claimed.", failure_code="APPROVAL_REUSED")

            _append_audit(
                session,
                "PROMOTED_AUTHORIZATION_CONSUMED",
                workflow_id=workflow.workflow_id,
                revision_id=snap.revision_id,
                proposal_id=snap.repair_proposal_id,
                approval_id=snap.historical_approval_id,
                verification_id=snap.verification_id,
                detail={"job_id": auth_ctx.job_id, "reservation_id": auth_ctx.reservation_id},
                now_utc=current_dt,
            )
            return auth_ctx
