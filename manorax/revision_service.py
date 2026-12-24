"""Transactional verified revision promotion and controlled rollback (P-EXP-011)."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import select, update

from manorax.database import session_scope
from manorax.db_models import (
    ApprovalModel,
    ArtifactModel,
    ExecutionReservationModel,
    ExecutionRunModel,
    RepairProposalModel,
    VerificationResultModel,
    WorkflowModel,
    WorkflowRevisionModel,
)
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import compute_policy_hash
from manorax.repair import compute_proposal_hash
from manorax.repair_schemas import RepairProposal
from manorax.store import ManoraxStore, PersistenceConflictError, PersistenceError, _append_audit
from manorax.verification_schemas import W01_OUTCOME_SPEC, OutcomeSpecification


def promote_verified_candidate(
    store: ManoraxStore,
    *,
    workflow_id: str,
    candidate_revision_id: str,
    verification_id: str,
    policy: RuntimePolicy,
    outcome_spec: OutcomeSpecification = W01_OUTCOME_SPEC,
    expected_active_revision_id: str | None = None,
    now_utc: datetime | None = None,
) -> WorkflowRevisionModel:
    """Atomically promote an independently VERIFIED candidate revision to active."""
    expected_pol_hash = compute_policy_hash(policy)
    expected_spec_hash = outcome_spec.canonical_hash()

    with session_scope(store.session_factory) as session:
        active_res = session.scalar(
            select(ExecutionReservationModel).where(
                ExecutionReservationModel.workflow_id == workflow_id,
                ExecutionReservationModel.status.in_(("RESERVED", "ORPHANED_LOCKED")),
            )
        )
        if active_res is not None:
            raise PersistenceConflictError("Cannot roll back while an execution reservation is active or locked.")

        wf = session.get(WorkflowModel, workflow_id)
        if wf is None or wf.active_revision_id is None:
            raise PersistenceError(f"Workflow {workflow_id} or active revision not found.")

        prev_active_id = wf.active_revision_id
        if expected_active_revision_id is not None and prev_active_id != expected_active_revision_id:
            raise PersistenceConflictError(
                f"Expected active revision {expected_active_revision_id}, found {prev_active_id}."
            )
        if expected_active_revision_id is not None and prev_active_id != expected_active_revision_id:
            raise PersistenceConflictError(
                f"Stale active revision: expected {expected_active_revision_id}, found {prev_active_id}."
            )

        orig_rev = session.get(WorkflowRevisionModel, prev_active_id)
        cand_rev = session.get(WorkflowRevisionModel, candidate_revision_id)
        if orig_rev is None or cand_rev is None:
            raise PersistenceError("Original or candidate revision not found.")
        if cand_rev.workflow_id != workflow_id or cand_rev.parent_revision_id != orig_rev.revision_id:
            raise PersistenceError("Candidate revision parent-child provenance mismatch.")
        if cand_rev.repair_proposal_id is None:
            raise PersistenceError("Candidate revision has no repair_proposal_id.")

        prop_row = session.get(RepairProposalModel, cand_rev.repair_proposal_id)
        if prop_row is None:
            raise PersistenceError("Repair proposal not found.")
        proposal = RepairProposal.model_validate_json(prop_row.proposal_json, strict=True)
        if proposal.proposal_hash != compute_proposal_hash(proposal):
            raise PersistenceError("Repair proposal hash tampering detected.")
        if prop_row.original_workflow_hash != orig_rev.workflow_hash or prop_row.candidate_workflow_hash != cand_rev.workflow_hash:
            raise PersistenceError("Proposal workflow hashes do not match revisions.")

        ver_row = session.get(VerificationResultModel, verification_id)
        if ver_row is None or ver_row.revision_id != candidate_revision_id:
            raise PersistenceError("VerificationResult not found for candidate revision.")
        if ver_row.status != "VERIFIED" or not ver_row.promotion_eligible:
            raise PersistenceError(f"Candidate is not VERIFIED/eligible (status={ver_row.status}).")
        if ver_row.workflow_hash != cand_rev.workflow_hash:
            raise PersistenceError("Verification workflow hash mismatch.")
        if ver_row.policy_id != policy.policy_id or ver_row.policy_hash != expected_pol_hash:
            raise PersistenceError("Verification policy provenance mismatch.")
        if ver_row.outcome_spec_hash != expected_spec_hash:
            raise PersistenceError("Verification outcome specification hash mismatch.")

        run_row = session.get(ExecutionRunModel, ver_row.run_id)
        if run_row is None or run_row.status != "ACTIONS_COMPLETED":
            raise PersistenceError("Verified run must have ACTIONS_COMPLETED status.")
        if run_row.repair_proposal_id != proposal.proposal_id or run_row.approval_id is None:
            raise PersistenceError("Execution run lacks repair proposal/approval provenance.")

        appr_row = session.get(ApprovalModel, run_row.approval_id)
        if appr_row is None or appr_row.decision != "APPROVE" or not appr_row.consumed:
            raise PersistenceError("Approval was not validly consumed.")
        if appr_row.proposal_id != proposal.proposal_id or appr_row.proposal_hash != proposal.proposal_hash:
            raise PersistenceError("Approval proposal binding mismatch.")

        art_row = session.query(ArtifactModel).filter_by(run_id=run_row.run_id, artifact_id="report").one_or_none()
        if art_row is None or art_row.sha256 != ver_row.artifact_sha256:
            raise PersistenceError("Artifact provenance hash mismatch.")

        # Atomic compare-and-set update on workflows.active_revision_id
        cas_res = session.execute(
            update(WorkflowModel)
            .where(
                WorkflowModel.workflow_id == workflow_id,
                WorkflowModel.active_revision_id == prev_active_id,
            )
            .values(active_revision_id=candidate_revision_id)
        )
        if cas_res.rowcount != 1:
            raise PersistenceConflictError("Concurrent promotion conflict detected.")

        orig_rev.lifecycle_status = "SUPERSEDED"
        cand_rev.lifecycle_status = "PROMOTED"
        _append_audit(
            session,
            "REVISION_PROMOTED",
            workflow_id=workflow_id,
            revision_id=candidate_revision_id,
            run_id=run_row.run_id,
            proposal_id=proposal.proposal_id,
            approval_id=appr_row.approval_id,
            verification_id=ver_row.verification_id,
            detail={
                "previous_active_revision_id": prev_active_id,
                "new_active_revision_id": candidate_revision_id,
            },
            now_utc=now_utc,
        )
        return cand_rev


def rollback_active_revision(
    store: ManoraxStore,
    *,
    workflow_id: str,
    target_revision_id: str,
    authorized_by: str,
    expected_active_revision_id: str,
    reason: str = "Explicit owner rollback",
    now_utc: datetime | None = None,
) -> WorkflowRevisionModel:
    """Explicitly roll back active_revision_id to a prior revision of the same workflow."""
    if not authorized_by or not authorized_by.strip():
        raise PersistenceError("Explicit authorization identity is required for rollback.")
    if not expected_active_revision_id or not expected_active_revision_id.strip():
        raise PersistenceError("Expected active revision identity is required for rollback.")

    with session_scope(store.session_factory) as session:
        active_res = session.scalar(
            select(ExecutionReservationModel).where(
                ExecutionReservationModel.workflow_id == workflow_id,
                ExecutionReservationModel.status.in_(("RESERVED", "ORPHANED_LOCKED")),
            )
        )
        if active_res is not None:
            raise PersistenceConflictError("Cannot roll back while an execution reservation is active or locked.")

        wf = session.get(WorkflowModel, workflow_id)
        if wf is None or wf.active_revision_id is None:
            raise PersistenceError(f"Workflow {workflow_id} not found.")

        expected_rev = session.get(WorkflowRevisionModel, expected_active_revision_id)
        if expected_rev is None or expected_rev.workflow_id != workflow_id:
            raise PersistenceError(
                f"Expected active revision {expected_active_revision_id} does not belong to {workflow_id}."
            )

        prev_active_id = wf.active_revision_id
        if prev_active_id != expected_active_revision_id:
            raise PersistenceConflictError(
                f"Expected active revision {expected_active_revision_id}, found {prev_active_id}."
            )
        target_rev = session.get(WorkflowRevisionModel, target_revision_id)
        if target_rev is None or target_rev.workflow_id != workflow_id:
            raise PersistenceError(f"Target revision {target_revision_id} does not belong to {workflow_id}.")
        if target_revision_id == prev_active_id:
            raise PersistenceError("Target revision is already active.")

        cas_res = session.execute(
            update(WorkflowModel)
            .where(
                WorkflowModel.workflow_id == workflow_id,
                WorkflowModel.active_revision_id == prev_active_id,
            )
            .values(active_revision_id=target_revision_id)
        )
        if cas_res.rowcount != 1:
            raise PersistenceConflictError("Concurrent active revision update during rollback.")

        prev_rev = session.get(WorkflowRevisionModel, prev_active_id)
        if prev_rev is not None:
            prev_rev.lifecycle_status = "ROLLED_BACK"
        target_rev.lifecycle_status = "ACTIVE"

        _append_audit(
            session,
            "REVISION_ROLLED_BACK",
            workflow_id=workflow_id,
            revision_id=target_revision_id,
            detail={
                "previous_active_revision_id": prev_active_id,
                "target_revision_id": target_revision_id,
                "authorized_by": authorized_by.strip(),
                "reason": reason,
            },
            now_utc=now_utc,
        )
        return target_rev
