"""Durable SQLite repository, run registry, and atomic approval store (P-EXP-011)."""

from __future__ import annotations

import hashlib
import json
import secrets
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from sqlalchemy import Engine, func, select, text, update
from sqlalchemy.orm import Session, sessionmaker

from manorax.approval import ApprovalError
from manorax.database import create_session_factory, session_scope
from manorax.db_models import (
    ApplicationJobModel,
    ApprovalModel,
    ArtifactModel,
    AuditEventModel,
    ExecutionReservationModel,
    ExecutionRunModel,
    RepairProposalModel,
    StepResultModel,
    VerificationResultModel,
    WorkflowModel,
    WorkflowRevisionModel,
)
from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.executor import compute_policy_hash
from manorax.generator import canonical_workflow_json, compute_workflow_hash
from manorax.repair import compute_proposal_hash
from manorax.repair_schemas import ApprovalDecision, ApprovalRecord, RepairProposal
from manorax.schemas import Workflow
from manorax.verification_schemas import VerificationResult


class PersistenceError(RuntimeError):
    """Base error for durable persistence failures."""


class PersistenceConflictError(PersistenceError):
    """Raised on duplicate IDs with conflicting content or concurrency conflicts."""


class ExecutionBusyError(PersistenceConflictError):
    """Raised when an active or locked execution reservation already exists."""


def _utc_now_str(now_utc: datetime | None = None) -> str:
    dt = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
    return dt.isoformat().replace("+00:00", "Z")


def _nonce_digest(raw_nonce: str) -> str:
    return hashlib.sha256(raw_nonce.encode("utf-8")).hexdigest()


def _append_audit(
    session: Session,
    event_type: str,
    *,
    workflow_id: str | None = None,
    revision_id: str | None = None,
    run_id: str | None = None,
    proposal_id: str | None = None,
    approval_id: str | None = None,
    verification_id: str | None = None,
    detail: dict[str, Any] | None = None,
    now_utc: datetime | None = None,
) -> None:
    session.add(
        AuditEventModel(
            event_type=event_type,
            workflow_id=workflow_id,
            revision_id=revision_id,
            run_id=run_id,
            proposal_id=proposal_id,
            approval_id=approval_id,
            verification_id=verification_id,
            detail_json=json.dumps(detail or {}, sort_keys=True, separators=(",", ":")),
            created_at=_utc_now_str(now_utc),
        )
    )


class DurableRunRegistry:
    """TrustedRunRegistry-compatible adapter backed by SQLite execution_runs."""

    def __init__(self, store: ManoraxStore) -> None:
        self._store = store

    def register(self, run_result: RunResult, run_dir: Path) -> None:
        self._store.record_run_result(run_result, run_dir)

    def get(self, run_id: str) -> tuple[RunResult, Path] | None:
        return self._store.get_trusted_run(run_id)


class DurableApprovalStore:
    """SQLite-backed atomic single-use approval store (stores nonce SHA-256 digest only)."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def issue_decision(
        self,
        proposal: RepairProposal,
        decision: ApprovalDecision,
        *,
        original_workflow: Workflow,
        policy: RuntimePolicy,
        approval_id: str | None = None,
        ttl_seconds: int = 300,
        now_utc: datetime | None = None,
    ) -> ApprovalRecord:
        if proposal.proposal_hash != compute_proposal_hash(proposal):
            raise ApprovalError("Proposal hash integrity check failed.", failure_code="APPROVAL_MISMATCH")
        if proposal.original_workflow_hash != compute_workflow_hash(original_workflow):
            raise ApprovalError("Proposal original workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
        if proposal.policy_hash != compute_policy_hash(policy):
            raise ApprovalError("Proposal policy hash mismatch.", failure_code="APPROVAL_MISMATCH")

        current_time = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
        bounded_ttl = max(1, min(ttl_seconds, 3600))
        decided_str = _utc_now_str(current_time)
        expires_str = _utc_now_str(current_time + timedelta(seconds=bounded_ttl))
        raw_nonce = secrets.token_urlsafe(24)

        record = ApprovalRecord(
            approval_id=approval_id or f"appr-{uuid.uuid4().hex[:12]}",
            proposal_id=proposal.proposal_id,
            proposal_hash=proposal.proposal_hash,
            failed_run_id=proposal.failed_run_id,
            original_workflow_hash=proposal.original_workflow_hash,
            candidate_workflow_hash=proposal.candidate_workflow_hash,
            policy_hash=proposal.policy_hash,
            intended_origin=policy.allowed_origin,
            proposed_locator=proposal.proposed_locator,
            decision=decision,
            decided_at=decided_str,
            expires_at=expires_str,
            nonce=raw_nonce,
        )

        with session_scope(self._session_factory) as session:
            prop_row = session.get(RepairProposalModel, proposal.proposal_id)
            if prop_row is None:
                raise ApprovalError("Proposal not found in durable store.", failure_code="APPROVAL_MISMATCH")

            session.add(
                ApprovalModel(
                    approval_id=record.approval_id,
                    proposal_id=record.proposal_id,
                    proposal_hash=record.proposal_hash,
                    failed_run_id=record.failed_run_id,
                    original_workflow_hash=record.original_workflow_hash,
                    candidate_workflow_hash=record.candidate_workflow_hash,
                    policy_hash=record.policy_hash,
                    intended_origin=record.intended_origin,
                    proposed_locator=record.proposed_locator,
                    decision=record.decision,
                    nonce_digest=_nonce_digest(raw_nonce),
                    consumed=False,
                    consumed_at=None,
                    decided_at=record.decided_at,
                    expires_at=record.expires_at,
                )
            )
            prop_row.lifecycle_status = "APPROVED" if decision == "APPROVE" else "DENIED"
            if decision == "APPROVE":
                cand_rev = session.get(WorkflowRevisionModel, prop_row.candidate_revision_id)
                if cand_rev is not None and cand_rev.lifecycle_status == "PROPOSED":
                    cand_rev.lifecycle_status = "APPROVED"
            _append_audit(
                session,
                "APPROVAL_GRANTED" if decision == "APPROVE" else "APPROVAL_DENIED",
                workflow_id=prop_row.workflow_id,
                revision_id=prop_row.candidate_revision_id,
                proposal_id=proposal.proposal_id,
                approval_id=record.approval_id,
                detail={"decision": decision, "proposed_locator": record.proposed_locator},
                now_utc=current_time,
            )
        return record

    def consume_for_execution(
        self,
        approval: ApprovalRecord,
        *,
        proposal: RepairProposal,
        original_workflow: Workflow,
        candidate_workflow: Workflow,
        policy: RuntimePolicy,
        now_utc: datetime | None = None,
    ) -> ApprovalRecord:
        current_time = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
        expected_digest = _nonce_digest(approval.nonce)

        with session_scope(self._session_factory) as session:
            row = session.get(ApprovalModel, approval.approval_id)
            if row is None:
                raise ApprovalError("Approval record not found in durable store.", failure_code="APPROVAL_MISMATCH")
            if row.nonce_digest != expected_digest:
                raise ApprovalError("Approval nonce mismatch.", failure_code="APPROVAL_MISMATCH")
            if row.consumed:
                raise ApprovalError("Approval nonce has already been consumed.", failure_code="APPROVAL_REUSED")
            if row.decision != "APPROVE":
                raise ApprovalError("Approval decision is DENY.", failure_code="APPROVAL_DENIED")

            expires_dt = datetime.fromisoformat(row.expires_at.replace("Z", "+00:00"))
            prop_expires_dt = datetime.fromisoformat(proposal.expires_at.replace("Z", "+00:00"))
            if current_time > expires_dt or current_time > prop_expires_dt:
                raise ApprovalError("Approval or proposal has expired.", failure_code="APPROVAL_EXPIRED")

            if proposal.proposal_hash != compute_proposal_hash(proposal):
                raise ApprovalError("Proposal content was tampered with.", failure_code="APPROVAL_MISMATCH")
            if row.proposal_id != proposal.proposal_id or row.proposal_hash != proposal.proposal_hash:
                raise ApprovalError("Approval does not match proposal.", failure_code="APPROVAL_MISMATCH")
            if row.original_workflow_hash != compute_workflow_hash(original_workflow):
                raise ApprovalError("Original workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
            if row.candidate_workflow_hash != compute_workflow_hash(candidate_workflow):
                raise ApprovalError("Candidate workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")
            if row.policy_hash != compute_policy_hash(policy):
                raise ApprovalError("Runtime policy hash mismatch.", failure_code="APPROVAL_MISMATCH")
            if row.intended_origin != policy.allowed_origin:
                raise ApprovalError("Intended origin mismatch.", failure_code="APPROVAL_MISMATCH")
            if row.proposed_locator != candidate_workflow.steps[3].locator.value:
                raise ApprovalError("Candidate locator mismatch.", failure_code="APPROVAL_MISMATCH")

            consumed_ts = _utc_now_str(current_time)
            res = session.execute(
                update(ApprovalModel)
                .where(
                    ApprovalModel.approval_id == approval.approval_id,
                    ApprovalModel.consumed.is_(False),
                    ApprovalModel.decision == "APPROVE",
                    ApprovalModel.nonce_digest == expected_digest,
                )
                .values(consumed=True, consumed_at=consumed_ts)
            )
            if res.rowcount != 1:
                raise ApprovalError("Approval nonce has already been consumed.", failure_code="APPROVAL_REUSED")

            prop_row = session.get(RepairProposalModel, proposal.proposal_id)
            if prop_row is not None:
                prop_row.lifecycle_status = "CONSUMED"
                _append_audit(
                    session,
                    "APPROVAL_CONSUMED",
                    workflow_id=prop_row.workflow_id,
                    revision_id=prop_row.candidate_revision_id,
                    proposal_id=proposal.proposal_id,
                    approval_id=approval.approval_id,
                    detail={"consumed_at": consumed_ts},
                    now_utc=current_time,
                )
        return approval


class ManoraxStore:
    """Durable SQLite persistence facade for workflows, runs, proposals, approvals, and verifications."""

    def __init__(self, engine: Engine) -> None:
        self.engine = engine
        self.session_factory = create_session_factory(engine)
        self.run_registry = DurableRunRegistry(self)
        self.approval_store = DurableApprovalStore(self.session_factory)

    @staticmethod
    def revision_id_for(workflow_id: str, version: int) -> str:
        return f"{workflow_id}:v{version}"

    def save_initial_workflow(
        self,
        workflow_input: Workflow | dict[str, Any],
        *,
        now_utc: datetime | None = None,
    ) -> WorkflowRevisionModel:
        workflow = (
            workflow_input
            if isinstance(workflow_input, Workflow)
            else Workflow.model_validate(workflow_input, strict=True)
        )
        if workflow.version != 1:
            raise PersistenceError("Initial workflow must have version=1.")

        wf_hash = compute_workflow_hash(workflow)
        wf_json = canonical_workflow_json(workflow)
        rev_id = self.revision_id_for(workflow.workflow_id, workflow.version)
        now_str = _utc_now_str(now_utc)

        with session_scope(self.session_factory) as session:
            existing_wf = session.get(WorkflowModel, workflow.workflow_id)
            if existing_wf is not None:
                existing_rev = session.get(WorkflowRevisionModel, rev_id)
                if existing_rev is not None and existing_rev.workflow_hash == wf_hash:
                    return existing_rev
                raise PersistenceConflictError(f"Workflow {workflow.workflow_id} already exists with different content.")

            session.add(
                WorkflowModel(
                    workflow_id=workflow.workflow_id,
                    name=workflow.name,
                    active_revision_id=None,
                    created_at=now_str,
                )
            )
            rev = WorkflowRevisionModel(
                revision_id=rev_id,
                workflow_id=workflow.workflow_id,
                version=1,
                workflow_hash=wf_hash,
                parent_revision_id=None,
                repair_proposal_id=None,
                lifecycle_status="ACTIVE",
                workflow_json=wf_json,
                created_at=now_str,
            )
            session.add(rev)
            session.flush()
            wf_row = session.get(WorkflowModel, workflow.workflow_id)
            assert wf_row is not None
            wf_row.active_revision_id = rev_id
            _append_audit(
                session,
                "WORKFLOW_CREATED",
                workflow_id=workflow.workflow_id,
                revision_id=rev_id,
                detail={"workflow_hash": wf_hash, "version": 1},
                now_utc=now_utc,
            )
            return rev

    def save_candidate_revision(
        self,
        candidate_workflow: Workflow,
        *,
        parent_revision_id: str,
        proposal: RepairProposal,
        now_utc: datetime | None = None,
    ) -> WorkflowRevisionModel:
        if proposal.proposal_hash != compute_proposal_hash(proposal):
            raise PersistenceError("RepairProposal hash integrity check failed.")

        cand_hash = compute_workflow_hash(candidate_workflow)
        if cand_hash != proposal.candidate_workflow_hash:
            raise PersistenceError("Candidate workflow hash does not match proposal.")

        cand_rev_id = self.revision_id_for(candidate_workflow.workflow_id, candidate_workflow.version)
        now_str = _utc_now_str(now_utc)

        with session_scope(self.session_factory) as session:
            parent_rev = session.get(WorkflowRevisionModel, parent_revision_id)
            if parent_rev is None:
                raise PersistenceError(f"Parent revision {parent_revision_id} not found.")
            if parent_rev.workflow_hash != proposal.original_workflow_hash:
                raise PersistenceError("Parent revision hash does not match proposal original_workflow_hash.")
            if candidate_workflow.version != parent_rev.version + 1:
                raise PersistenceError("Candidate revision version must increment parent version by 1.")

            existing = session.get(WorkflowRevisionModel, cand_rev_id)
            if existing is not None:
                if existing.workflow_hash == cand_hash and existing.repair_proposal_id == proposal.proposal_id:
                    return existing
                raise PersistenceConflictError(f"Revision {cand_rev_id} already exists with conflicting content.")

            rev = WorkflowRevisionModel(
                revision_id=cand_rev_id,
                workflow_id=candidate_workflow.workflow_id,
                version=candidate_workflow.version,
                workflow_hash=cand_hash,
                parent_revision_id=parent_revision_id,
                repair_proposal_id=proposal.proposal_id,
                lifecycle_status="PROPOSED",
                workflow_json=canonical_workflow_json(candidate_workflow),
                created_at=now_str,
            )
            session.add(rev)
            _append_audit(
                session,
                "REVISION_CREATED",
                workflow_id=candidate_workflow.workflow_id,
                revision_id=cand_rev_id,
                proposal_id=proposal.proposal_id,
                detail={"parent_revision_id": parent_revision_id, "workflow_hash": cand_hash},
                now_utc=now_utc,
            )
            return rev

    def get_workflow_revision(self, revision_id: str) -> Workflow:
        with self.session_factory() as session:
            rev = session.get(WorkflowRevisionModel, revision_id)
            if rev is None:
                raise PersistenceError(f"Revision {revision_id} not found.")
            return Workflow.model_validate_json(rev.workflow_json, strict=True)

    def get_active_revision(self, workflow_id: str) -> WorkflowRevisionModel:
        with self.session_factory() as session:
            wf = session.get(WorkflowModel, workflow_id)
            if wf is None or wf.active_revision_id is None:
                raise PersistenceError(f"Active revision not found for {workflow_id}.")
            rev = session.get(WorkflowRevisionModel, wf.active_revision_id)
            if rev is None:
                raise PersistenceError(f"Active revision row missing for {workflow_id}.")
            return rev

    def record_run_result(
        self,
        run_result: RunResult,
        run_dir: Path,
        *,
        now_utc: datetime | None = None,
    ) -> ExecutionRunModel:
        rev_id = self.revision_id_for(run_result.workflow_id, run_result.workflow_version)
        now_str = _utc_now_str(now_utc)
        resolved_dir = str(run_dir.resolve())

        with session_scope(self.session_factory) as session:
            existing = session.get(ExecutionRunModel, run_result.run_id)
            if existing is not None:
                raise PersistenceConflictError(f"Duplicate run_id {run_result.run_id} rejected.")

            rev = session.get(WorkflowRevisionModel, rev_id)
            if rev is None or rev.workflow_hash != run_result.workflow_hash:
                raise PersistenceError(f"Untrusted or unknown workflow revision {rev_id} for run {run_result.run_id}.")

            run_row = ExecutionRunModel(
                run_id=run_result.run_id,
                workflow_id=run_result.workflow_id,
                revision_id=rev_id,
                workflow_hash=run_result.workflow_hash,
                policy_id=run_result.policy_id,
                policy_hash=run_result.policy_hash,
                status=run_result.status,
                failed_step_id=run_result.failed_step_id,
                failure_code=run_result.failure_code,
                repair_proposal_id=run_result.repair_proposal_id,
                approval_id=run_result.approval_id,
                run_dir=resolved_dir,
                run_result_json=run_result.model_dump_json(),
                created_at=now_str,
            )
            session.add(run_row)
            session.flush()

            for step in run_result.steps:
                session.add(
                    StepResultModel(
                        run_id=run_result.run_id,
                        step_id=step.step_id,
                        action=step.action,
                        locator=step.locator,
                        status=step.status,
                        dispatch_state=step.dispatch_state,
                        failure_code=step.failure_code,
                        step_json=step.model_dump_json(),
                    )
                )

            for art in run_result.artifacts:
                session.add(
                    ArtifactModel(
                        run_id=run_result.run_id,
                        artifact_id=art.artifact_id,
                        relative_path=art.relative_path,
                        run_dir=resolved_dir,
                        size_bytes=art.size_bytes,
                        sha256=art.sha256,
                        created_at=now_str,
                    )
                )

            if rev.version > 1 and run_result.status == "ACTIONS_COMPLETED" and rev.lifecycle_status in {"PROPOSED", "APPROVED"}:
                rev.lifecycle_status = "EXECUTED"

            _append_audit(
                session,
                "EXECUTION_COMPLETED" if run_result.status == "ACTIONS_COMPLETED" else "EXECUTION_FAILED",
                workflow_id=run_result.workflow_id,
                revision_id=rev_id,
                run_id=run_result.run_id,
                proposal_id=run_result.repair_proposal_id,
                approval_id=run_result.approval_id,
                detail={"status": run_result.status, "failure_code": run_result.failure_code},
                now_utc=now_utc,
            )
            return run_row

    def get_trusted_run(self, run_id: str) -> tuple[RunResult, Path] | None:
        with self.session_factory() as session:
            row = session.get(ExecutionRunModel, run_id)
            if row is None:
                return None
            return RunResult.model_validate_json(row.run_result_json, strict=True), Path(row.run_dir)

    def save_repair_proposal(
        self,
        proposal: RepairProposal,
        *,
        original_revision_id: str,
        candidate_revision_id: str,
        now_utc: datetime | None = None,
    ) -> RepairProposalModel:
        if proposal.proposal_hash != compute_proposal_hash(proposal):
            raise PersistenceError("RepairProposal hash integrity check failed.")

        with session_scope(self.session_factory) as session:
            existing = session.get(RepairProposalModel, proposal.proposal_id)
            if existing is not None:
                if existing.proposal_hash == proposal.proposal_hash:
                    return existing
                raise PersistenceConflictError(f"Duplicate proposal_id {proposal.proposal_id} with conflicting content.")

            row = RepairProposalModel(
                proposal_id=proposal.proposal_id,
                failed_run_id=proposal.failed_run_id,
                workflow_id=proposal.workflow_id,
                original_revision_id=original_revision_id,
                candidate_revision_id=candidate_revision_id,
                original_workflow_hash=proposal.original_workflow_hash,
                candidate_workflow_hash=proposal.candidate_workflow_hash,
                policy_id=proposal.policy_id,
                policy_hash=proposal.policy_hash,
                original_locator=proposal.original_locator,
                proposed_locator=proposal.proposed_locator,
                score=proposal.score,
                proposal_hash=proposal.proposal_hash,
                lifecycle_status=proposal.status,
                proposal_json=proposal.model_dump_json(),
                created_at=proposal.created_at,
                expires_at=proposal.expires_at,
            )
            session.add(row)
            _append_audit(
                session,
                "REPAIR_PROPOSAL_CREATED",
                workflow_id=proposal.workflow_id,
                revision_id=candidate_revision_id,
                run_id=proposal.failed_run_id,
                proposal_id=proposal.proposal_id,
                detail={"score": proposal.score, "proposed_locator": proposal.proposed_locator},
                now_utc=now_utc,
            )
            return row

    def record_abstention(
        self,
        *,
        workflow_id: str,
        run_id: str,
        reason: str,
        now_utc: datetime | None = None,
    ) -> None:
        with session_scope(self.session_factory) as session:
            _append_audit(
                session,
                "REPAIR_ABSTAINED",
                workflow_id=workflow_id,
                run_id=run_id,
                detail={"reason": reason},
                now_utc=now_utc,
            )

    def save_verification_result(
        self,
        verification: VerificationResult,
        *,
        now_utc: datetime | None = None,
    ) -> VerificationResultModel:
        rev_id = self.revision_id_for(verification.workflow_id, verification.workflow_version)

        with session_scope(self.session_factory) as session:
            existing = session.get(VerificationResultModel, verification.verification_id)
            if existing is not None:
                raise PersistenceConflictError(f"Duplicate verification_id {verification.verification_id}.")

            run_row = session.get(ExecutionRunModel, verification.run_id)
            if run_row is None or run_row.workflow_hash != verification.workflow_hash:
                raise PersistenceError("VerificationResult does not match a trusted persisted run.")

            row = VerificationResultModel(
                verification_id=verification.verification_id,
                run_id=verification.run_id,
                workflow_id=verification.workflow_id,
                revision_id=rev_id,
                workflow_hash=verification.workflow_hash,
                policy_id=verification.policy_id,
                policy_hash=verification.policy_hash,
                outcome_spec_id=verification.outcome_spec_id,
                outcome_spec_version=verification.outcome_spec_version,
                outcome_spec_hash=verification.outcome_spec_hash,
                artifact_id=verification.artifact_id,
                artifact_sha256=verification.artifact_sha256,
                status=verification.status,
                failure_code=verification.failure_code,
                repair_proposal_id=verification.repair_proposal_id,
                approval_id=verification.approval_id,
                promotion_eligible=verification.promotion_eligible,
                verification_json=verification.model_dump_json(),
                verified_at=verification.verified_at,
            )
            session.add(row)

            rev_row = session.get(WorkflowRevisionModel, rev_id)
            if rev_row is not None and rev_row.version > 1:
                if verification.status == "VERIFIED" and verification.promotion_eligible:
                    if rev_row.lifecycle_status not in {"PROMOTED", "SUPERSEDED", "ROLLED_BACK"}:
                        rev_row.lifecycle_status = "VERIFIED"
                elif verification.status == "NOT_VERIFIED":
                    if rev_row.lifecycle_status not in {"PROMOTED", "SUPERSEDED", "ROLLED_BACK"}:
                        rev_row.lifecycle_status = "REJECTED"

            _append_audit(
                session,
                "VERIFICATION_COMPLETED" if verification.status == "VERIFIED" else "VERIFICATION_FAILED",
                workflow_id=verification.workflow_id,
                revision_id=rev_id,
                run_id=verification.run_id,
                proposal_id=verification.repair_proposal_id,
                approval_id=verification.approval_id,
                verification_id=verification.verification_id,
                detail={"status": verification.status, "failure_code": verification.failure_code},
                now_utc=now_utc,
            )
            return row

    def list_audit_events(self, workflow_id: str | None = None) -> list[AuditEventModel]:
        with self.session_factory() as session:
            stmt = select(AuditEventModel).order_by(AuditEventModel.event_id.asc())
            if workflow_id is not None:
                stmt = stmt.where(AuditEventModel.workflow_id == workflow_id)
            return list(session.scalars(stmt).all())

    def list_workflows(
        self,
        *,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[tuple[WorkflowModel, WorkflowRevisionModel | None]], int]:
        """Return deterministically ordered workflow rows with their active revision and total count."""
        with self.session_factory() as session:
            total = int(session.scalar(select(func.count()).select_from(WorkflowModel)) or 0)
            stmt = (
                select(WorkflowModel)
                .order_by(WorkflowModel.created_at.desc(), WorkflowModel.workflow_id.asc())
                .limit(limit)
                .offset(offset)
            )
            workflows = list(session.scalars(stmt).all())
            results: list[tuple[WorkflowModel, WorkflowRevisionModel | None]] = []
            for wf in workflows:
                active_rev = (
                    session.get(WorkflowRevisionModel, wf.active_revision_id)
                    if wf.active_revision_id is not None
                    else None
                )
                results.append((wf, active_rev))
            return results, total

    def get_workflow_record(self, workflow_id: str) -> tuple[WorkflowModel, WorkflowRevisionModel | None] | None:
        """Return a workflow row and its active revision row, or None if not found."""
        with self.session_factory() as session:
            wf = session.get(WorkflowModel, workflow_id)
            if wf is None:
                return None
            active_rev = (
                session.get(WorkflowRevisionModel, wf.active_revision_id)
                if wf.active_revision_id is not None
                else None
            )
            return wf, active_rev

    def list_revisions(
        self,
        workflow_id: str,
        *,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[WorkflowRevisionModel], int]:
        """Return deterministically ordered revisions belonging to workflow_id."""
        with self.session_factory() as session:
            total = int(
                session.scalar(
                    select(func.count())
                    .select_from(WorkflowRevisionModel)
                    .where(WorkflowRevisionModel.workflow_id == workflow_id)
                )
                or 0
            )
            stmt = (
                select(WorkflowRevisionModel)
                .where(WorkflowRevisionModel.workflow_id == workflow_id)
                .order_by(WorkflowRevisionModel.version.asc(), WorkflowRevisionModel.revision_id.asc())
                .limit(limit)
                .offset(offset)
            )
            return list(session.scalars(stmt).all()), total

    def get_revision_record(self, workflow_id: str, revision_id: str) -> WorkflowRevisionModel | None:
        """Return a revision row only if it belongs to workflow_id."""
        with self.session_factory() as session:
            stmt = select(WorkflowRevisionModel).where(
                WorkflowRevisionModel.workflow_id == workflow_id,
                WorkflowRevisionModel.revision_id == revision_id,
            )
            return session.scalar(stmt)

    def acquire_execution_reservation_and_job(
        self,
        *,
        job_id: str,
        reservation_id: str,
        workflow_id: str,
        revision_id: str,
        job_type: str = "RUN_WORKFLOW",
        auth_mode: str = "V1_ORIGINAL",
        proposal_id: str | None = None,
        approval_id: str | None = None,
        expected_active_revision_id: str | None = None,
        ttl_seconds: int = 120,
        now_utc: datetime | None = None,
    ) -> tuple[ApplicationJobModel, ExecutionReservationModel]:
        """Atomically acquire a single-slot execution reservation and create a QUEUED job."""
        current_dt = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
        now_str = _utc_now_str(current_dt)
        expires_str = _utc_now_str(current_dt + timedelta(seconds=ttl_seconds))

        with session_scope(self.session_factory) as session:
            session.execute(text("BEGIN IMMEDIATE"))
            active_res = session.scalar(
                select(ExecutionReservationModel).where(
                    ExecutionReservationModel.status.in_(("RESERVED", "ORPHANED_LOCKED"))
                )
            )
            if active_res is not None:
                raise ExecutionBusyError("An execution reservation is already active or locked.")

            wf_row = session.get(WorkflowModel, workflow_id)
            if wf_row is None:
                raise PersistenceError(f"Workflow {workflow_id} not found.")
            if expected_active_revision_id is not None and wf_row.active_revision_id != expected_active_revision_id:
                raise PersistenceConflictError(
                    f"Active revision changed from {expected_active_revision_id} to {wf_row.active_revision_id}."
                )
            rev_row = session.get(WorkflowRevisionModel, revision_id)
            if rev_row is None or rev_row.workflow_id != workflow_id:
                raise PersistenceError(f"Revision {revision_id} does not belong to {workflow_id}.")

            job = ApplicationJobModel(
                job_id=job_id,
                job_type=job_type,
                workflow_id=workflow_id,
                revision_id=revision_id,
                run_id=None,
                proposal_id=proposal_id,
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
                revision_id=revision_id,
                job_id=job_id,
                auth_mode=auth_mode,
                approval_id=approval_id,
                auth_token_digest=None,
                consumed=False,
                worker_pid=None,
                status="RESERVED",
                created_at=now_str,
                expires_at=expires_str,
            )
            session.add(reservation)
            return job, reservation

    def mark_job_running(
        self,
        job_id: str,
        *,
        worker_pid: int | None = None,
        reservation_id: str | None = None,
        now_utc: datetime | None = None,
    ) -> None:
        now_str = _utc_now_str(now_utc)
        with session_scope(self.session_factory) as session:
            job = session.get(ApplicationJobModel, job_id)
            if job is None:
                raise PersistenceError(f"Job {job_id} not found.")
            job.status = "RUNNING"
            job.updated_at = now_str
            if reservation_id is not None and worker_pid is not None:
                res = session.get(ExecutionReservationModel, reservation_id)
                if res is not None:
                    res.worker_pid = worker_pid

    def attach_reservation_pid(self, reservation_id: str, worker_pid: int) -> None:
        with session_scope(self.session_factory) as session:
            res = session.get(ExecutionReservationModel, reservation_id)
            if res is not None:
                res.worker_pid = worker_pid

    def complete_job_and_release_reservation(
        self,
        *,
        job_id: str,
        reservation_id: str,
        job_status: str,
        run_id: str | None = None,
        error_code: str | None = None,
        reservation_status: str = "COMPLETED",
        now_utc: datetime | None = None,
    ) -> None:
        """Persist terminal job status and release/update reservation after confirmed termination."""
        now_str = _utc_now_str(now_utc)
        with session_scope(self.session_factory) as session:
            job = session.get(ApplicationJobModel, job_id)
            if job is not None:
                job.status = job_status
                job.run_id = run_id if run_id is not None else job.run_id
                job.error_code = error_code
                job.updated_at = now_str
            res = session.get(ExecutionReservationModel, reservation_id)
            if res is not None:
                res.status = reservation_status

    def recover_interrupted_jobs_and_reservations(
        self,
        *,
        is_pid_alive: Any | None = None,
        now_utc: datetime | None = None,
    ) -> int:
        """Conservatively recover interrupted non-terminal jobs and reservations on startup."""
        now_str = _utc_now_str(now_utc)
        recovered = 0
        with session_scope(self.session_factory) as session:
            session.execute(text("BEGIN IMMEDIATE"))
            non_terminal_jobs = list(
                session.scalars(
                    select(ApplicationJobModel).where(ApplicationJobModel.status.in_(("QUEUED", "RUNNING")))
                ).all()
            )
            for job in non_terminal_jobs:
                res = session.scalar(
                    select(ExecutionReservationModel).where(ExecutionReservationModel.job_id == job.job_id)
                )
                pid_alive = False
                if res is not None and res.worker_pid is not None and is_pid_alive is not None:
                    pid_alive = bool(is_pid_alive(res.worker_pid))

                if job.status == "QUEUED" and (res is None or res.worker_pid is None):
                    job.status = "FAILED"
                    job.error_code = "INTERRUPTED_BEFORE_START"
                    if res is not None and res.status == "RESERVED":
                        res.status = "ORPHANED"
                else:
                    job.status = "OUTCOME_UNKNOWN"
                    job.error_code = "INTERRUPTED_AT_STARTUP"
                    if res is not None and res.status == "RESERVED":
                        res.status = "ORPHANED_LOCKED" if pid_alive else "ORPHANED"
                job.updated_at = now_str
                recovered += 1

            stray_reservations = list(
                session.scalars(
                    select(ExecutionReservationModel).where(ExecutionReservationModel.status == "RESERVED")
                ).all()
            )
            for res in stray_reservations:
                pid_alive = bool(res.worker_pid is not None and is_pid_alive is not None and is_pid_alive(res.worker_pid))
                res.status = "ORPHANED_LOCKED" if pid_alive else "ORPHANED"
                recovered += 1
            return recovered

    def get_job(self, job_id: str) -> ApplicationJobModel | None:
        with self.session_factory() as session:
            return session.get(ApplicationJobModel, job_id)

    def get_reservation(self, reservation_id: str) -> ExecutionReservationModel | None:
        with self.session_factory() as session:
            return session.get(ExecutionReservationModel, reservation_id)

    def list_runs(
        self,
        *,
        workflow_id: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[ExecutionRunModel], int]:
        with self.session_factory() as session:
            count_stmt = select(func.count()).select_from(ExecutionRunModel)
            stmt = select(ExecutionRunModel)
            if workflow_id is not None:
                count_stmt = count_stmt.where(ExecutionRunModel.workflow_id == workflow_id)
                stmt = stmt.where(ExecutionRunModel.workflow_id == workflow_id)
            total = int(session.scalar(count_stmt) or 0)
            stmt = stmt.order_by(ExecutionRunModel.created_at.desc(), ExecutionRunModel.run_id.asc()).limit(limit).offset(offset)
            return list(session.scalars(stmt).all()), total

    def get_run_record(self, run_id: str) -> ExecutionRunModel | None:
        with self.session_factory() as session:
            return session.get(ExecutionRunModel, run_id)

    def list_repair_proposals(
        self,
        *,
        workflow_id: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[RepairProposalModel], int]:
        with self.session_factory() as session:
            count_stmt = select(func.count()).select_from(RepairProposalModel)
            stmt = select(RepairProposalModel)
            if workflow_id is not None:
                count_stmt = count_stmt.where(RepairProposalModel.workflow_id == workflow_id)
                stmt = stmt.where(RepairProposalModel.workflow_id == workflow_id)
            total = int(session.scalar(count_stmt) or 0)
            stmt = (
                stmt.order_by(RepairProposalModel.created_at.desc(), RepairProposalModel.proposal_id.asc())
                .limit(limit)
                .offset(offset)
            )
            return list(session.scalars(stmt).all()), total

    def get_repair_proposal_record(self, proposal_id: str) -> RepairProposalModel | None:
        with self.session_factory() as session:
            return session.get(RepairProposalModel, proposal_id)

    def get_repair_proposal_by_run(self, failed_run_id: str) -> RepairProposalModel | None:
        with self.session_factory() as session:
            stmt = select(RepairProposalModel).where(RepairProposalModel.failed_run_id == failed_run_id)
            return session.scalar(stmt)

    def get_approval_record(self, approval_id: str) -> ApprovalModel | None:
        with self.session_factory() as session:
            return session.get(ApprovalModel, approval_id)

    def get_latest_approval_for_proposal(self, proposal_id: str) -> ApprovalModel | None:
        with self.session_factory() as session:
            stmt = (
                select(ApprovalModel)
                .where(ApprovalModel.proposal_id == proposal_id)
                .order_by(ApprovalModel.decided_at.desc(), ApprovalModel.approval_id.asc())
            )
            return session.scalar(stmt)

    def get_verification_by_run(self, run_id: str) -> VerificationResultModel | None:
        with self.session_factory() as session:
            stmt = (
                select(VerificationResultModel)
                .where(VerificationResultModel.run_id == run_id)
                .order_by(VerificationResultModel.verified_at.desc(), VerificationResultModel.verification_id.asc())
            )
            return session.scalar(stmt)

    def get_verification_record(self, verification_id: str) -> VerificationResultModel | None:
        with self.session_factory() as session:
            return session.get(VerificationResultModel, verification_id)

    def list_audit_events_paginated(
        self,
        *,
        workflow_id: str | None = None,
        run_id: str | None = None,
        event_type: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[AuditEventModel], int]:
        with self.session_factory() as session:
            count_stmt = select(func.count()).select_from(AuditEventModel)
            stmt = select(AuditEventModel)
            if workflow_id is not None:
                count_stmt = count_stmt.where(AuditEventModel.workflow_id == workflow_id)
                stmt = stmt.where(AuditEventModel.workflow_id == workflow_id)
            if run_id is not None:
                count_stmt = count_stmt.where(AuditEventModel.run_id == run_id)
                stmt = stmt.where(AuditEventModel.run_id == run_id)
            if event_type is not None:
                count_stmt = count_stmt.where(AuditEventModel.event_type == event_type)
                stmt = stmt.where(AuditEventModel.event_type == event_type)
            total = int(session.scalar(count_stmt) or 0)
            stmt = stmt.order_by(AuditEventModel.event_id.asc()).limit(limit).offset(offset)
            return list(session.scalars(stmt).all()), total
