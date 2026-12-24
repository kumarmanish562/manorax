"""Explicit human approval store with single-use nonces, expiry, and atomic consumption."""

from __future__ import annotations

import secrets
import threading
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from manorax.execution_schemas import FailureCode, RuntimePolicy
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.repair import compute_proposal_hash
from manorax.repair_schemas import ApprovalDecision, ApprovalRecord, RepairProposal
from manorax.schemas import Workflow


class ApprovalError(Exception):
    """Raised when repair authorization is missing, denied, expired, reused, or mismatched."""

    def __init__(self, message: str, *, failure_code: FailureCode) -> None:
        super().__init__(message)
        self.failure_code: FailureCode = failure_code


@dataclass
class _StoredApproval:
    record: ApprovalRecord
    consumed: bool = False


class ApprovalStore:
    """Thread-safe in-memory approval store (fails closed after restart; no cross-process durability)."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._records: dict[str, _StoredApproval] = {}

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
        """Issue and register a bound APPROVE or DENY authorization record."""
        if proposal.proposal_hash != compute_proposal_hash(proposal):
            raise ApprovalError("Proposal hash integrity check failed.", failure_code="APPROVAL_MISMATCH")

        if proposal.original_workflow_hash != compute_workflow_hash(original_workflow):
            raise ApprovalError("Proposal original workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")

        if proposal.policy_hash != compute_policy_hash(policy):
            raise ApprovalError("Proposal policy hash mismatch.", failure_code="APPROVAL_MISMATCH")

        current_time = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
        bounded_ttl = max(1, min(ttl_seconds, 3600))
        decided_str = current_time.isoformat().replace("+00:00", "Z")
        expires_str = (current_time + timedelta(seconds=bounded_ttl)).isoformat().replace("+00:00", "Z")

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
            nonce=secrets.token_urlsafe(24),
        )
        with self._lock:
            self._records[record.approval_id] = _StoredApproval(record=record, consumed=False)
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
        """Atomically validate and consume a single-use APPROVE authorization before execution."""
        current_time = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)

        with self._lock:
            stored = self._records.get(approval.approval_id)
            if stored is None:
                raise ApprovalError("Approval record not found in trusted store.", failure_code="APPROVAL_MISMATCH")

            if stored.record.nonce != approval.nonce:
                raise ApprovalError("Approval nonce mismatch.", failure_code="APPROVAL_MISMATCH")

            if stored.consumed:
                raise ApprovalError("Approval nonce has already been consumed.", failure_code="APPROVAL_REUSED")

            if stored.record.decision != "APPROVE":
                raise ApprovalError("Approval decision is DENY.", failure_code="APPROVAL_DENIED")

            expires_dt = datetime.fromisoformat(stored.record.expires_at.replace("Z", "+00:00"))
            prop_expires_dt = datetime.fromisoformat(proposal.expires_at.replace("Z", "+00:00"))
            if current_time > expires_dt or current_time > prop_expires_dt:
                raise ApprovalError("Approval or proposal has expired.", failure_code="APPROVAL_EXPIRED")

            if proposal.proposal_hash != compute_proposal_hash(proposal):
                raise ApprovalError("Proposal content was tampered with.", failure_code="APPROVAL_MISMATCH")

            if stored.record.proposal_id != proposal.proposal_id or stored.record.proposal_hash != proposal.proposal_hash:
                raise ApprovalError("Approval does not match proposal.", failure_code="APPROVAL_MISMATCH")

            if stored.record.original_workflow_hash != compute_workflow_hash(original_workflow):
                raise ApprovalError("Original workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")

            if stored.record.candidate_workflow_hash != compute_workflow_hash(candidate_workflow):
                raise ApprovalError("Candidate workflow hash mismatch.", failure_code="APPROVAL_MISMATCH")

            if stored.record.policy_hash != compute_policy_hash(policy):
                raise ApprovalError("Runtime policy hash mismatch.", failure_code="APPROVAL_MISMATCH")

            if stored.record.intended_origin != policy.allowed_origin:
                raise ApprovalError("Intended origin mismatch.", failure_code="APPROVAL_MISMATCH")

            candidate_locator = candidate_workflow.steps[3].locator.value
            if stored.record.proposed_locator != candidate_locator:
                raise ApprovalError("Candidate locator mismatch.", failure_code="APPROVAL_MISMATCH")

            stored.consumed = True
            return stored.record
