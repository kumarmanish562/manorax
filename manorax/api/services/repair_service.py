"""Application service for deterministic repair proposal generation, persistence, and approval."""

from __future__ import annotations

import threading
from typing import Any

from manorax.api.schemas.repairs import (
    ApprovalSummaryResponse,
    RepairProposalDetailResponse,
    RepairProposalListResponse,
    RepairProposalSummary,
)
from manorax.api.services.orchestrator import RunNotFoundError
from manorax.db_models import RepairProposalModel
from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.failure_detection import evaluate_repair_eligibility
from manorax.repair import compute_proposal_hash, discover_v2_candidates, evaluate_and_propose_repair
from manorax.repair_schemas import ApprovalDecision, ApprovalRecord, RepairProposal
from manorax.schemas import Workflow
from manorax.store import ManoraxStore


class ProposalNotFoundError(LookupError):
    """Raised when a repair proposal does not exist."""


class RepairNotEligibleError(ValueError):
    """Raised when a run is not eligible for controlled V1-to-V2 repair."""


class RepairAbstentionError(RuntimeError):
    """Raised when candidate discovery/scoring abstains (AMBIGUOUS or NO_CANDIDATE)."""

    def __init__(self, outcome: str, reason: str) -> None:
        super().__init__(reason)
        self.outcome = outcome


class ProposalStateConflictError(RuntimeError):
    """Raised when a proposal lifecycle transition is invalid or already decided."""


class ApprovalVault:
    """Thread-safe in-memory server-side holder for single-use ApprovalRecord nonces."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._records: dict[str, ApprovalRecord] = {}

    def put(self, record: ApprovalRecord) -> None:
        with self._lock:
            self._records[record.approval_id] = record

    def get(self, approval_id: str) -> ApprovalRecord | None:
        with self._lock:
            return self._records.get(approval_id)

    def clear(self) -> None:
        with self._lock:
            self._records.clear()


def _to_summary(row: RepairProposalModel) -> RepairProposalSummary:
    return RepairProposalSummary(
        proposal_id=row.proposal_id,
        failed_run_id=row.failed_run_id,
        workflow_id=row.workflow_id,
        original_revision_id=row.original_revision_id,
        candidate_revision_id=row.candidate_revision_id,
        original_locator=row.original_locator,
        proposed_locator=row.proposed_locator,
        score=row.score,
        lifecycle_status=row.lifecycle_status,
        created_at=row.created_at,
        expires_at=row.expires_at,
    )


class RepairService:
    """Orchestrates deterministic repair discovery/scoring and durable approval issuance."""

    def __init__(
        self,
        store: ManoraxStore,
        approval_vault: ApprovalVault,
        *,
        policy: RuntimePolicy | None = None,
    ) -> None:
        self._store = store
        self._vault = approval_vault
        self._policy = policy if policy is not None else RuntimePolicy()

    def _to_detail(self, row: RepairProposalModel) -> RepairProposalDetailResponse:
        prop = RepairProposal.model_validate_json(row.proposal_json, strict=True)
        latest_appr = self._store.get_latest_approval_for_proposal(row.proposal_id)
        return RepairProposalDetailResponse(
            proposal_id=prop.proposal_id,
            failed_run_id=prop.failed_run_id,
            workflow_id=prop.workflow_id,
            original_revision_id=row.original_revision_id,
            candidate_revision_id=row.candidate_revision_id,
            original_workflow_version=prop.original_workflow_version,
            original_workflow_hash=prop.original_workflow_hash,
            candidate_workflow_hash=prop.candidate_workflow_hash,
            policy_id=prop.policy_id,
            policy_hash=prop.policy_hash,
            failed_step_id=prop.failed_step_id,
            original_locator=prop.original_locator,
            proposed_locator=prop.proposed_locator,
            score=prop.score,
            score_breakdown=prop.score_breakdown,
            hard_gates=prop.hard_gates,
            proposal_hash=prop.proposal_hash,
            lifecycle_status=row.lifecycle_status,
            latest_approval_id=latest_appr.approval_id if latest_appr is not None else None,
            latest_decision=latest_appr.decision if latest_appr is not None else None,
            created_at=prop.created_at,
            expires_at=prop.expires_at,
        )

    def generate_proposal_for_run(
        self,
        run_id: str,
        *,
        target_url: str = "http://127.0.0.1:8765/reports?variant=v2",
        page_override: Any | None = None,
    ) -> tuple[RepairProposalDetailResponse, bool]:
        run_row = self._store.get_run_record(run_id)
        if run_row is None:
            raise RunNotFoundError(f"Run {run_id} not found.")

        existing = self._store.get_repair_proposal_by_run(run_id)
        if existing is not None:
            return self._to_detail(existing), False

        run_result = RunResult.model_validate_json(run_row.run_result_json, strict=True)
        orig_workflow: Workflow = self._store.get_workflow_revision(run_row.revision_id)

        eligible, reason = evaluate_repair_eligibility(run_result, orig_workflow, self._policy)
        if not eligible:
            raise RepairNotEligibleError(reason or "Run is not eligible for repair.")

        observations = discover_v2_candidates(
            self._policy,
            target_url=target_url,
            page_override=page_override,
        )
        eval_res = evaluate_and_propose_repair(
            run_result,
            orig_workflow,
            self._policy,
            observations,
        )
        if eval_res.outcome != "PROPOSAL_CREATED" or eval_res.proposal is None or eval_res.candidate_revision is None:
            self._store.record_abstention(
                workflow_id=run_row.workflow_id,
                run_id=run_id,
                reason=eval_res.reason or eval_res.outcome,
            )
            raise RepairAbstentionError(eval_res.outcome, eval_res.reason or "Repair abstained.")

        cand_rev_row = self._store.save_candidate_revision(
            eval_res.candidate_revision.workflow,
            parent_revision_id=run_row.revision_id,
            proposal=eval_res.proposal,
        )
        prop_row = self._store.save_repair_proposal(
            eval_res.proposal,
            original_revision_id=run_row.revision_id,
            candidate_revision_id=cand_rev_row.revision_id,
        )
        return self._to_detail(prop_row), True

    def list_proposals(
        self,
        *,
        workflow_id: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> RepairProposalListResponse:
        rows, total = self._store.list_repair_proposals(workflow_id=workflow_id, limit=limit, offset=offset)
        return RepairProposalListResponse(
            items=[_to_summary(row) for row in rows],
            total=total,
            limit=limit,
            offset=offset,
        )

    def get_proposal_detail(self, proposal_id: str) -> RepairProposalDetailResponse:
        row = self._store.get_repair_proposal_record(proposal_id)
        if row is None:
            raise ProposalNotFoundError(f"Repair proposal {proposal_id} not found.")
        return self._to_detail(row)

    def decide_proposal(self, proposal_id: str, decision: ApprovalDecision) -> ApprovalSummaryResponse:
        row = self._store.get_repair_proposal_record(proposal_id)
        if row is None:
            raise ProposalNotFoundError(f"Repair proposal {proposal_id} not found.")
        if row.lifecycle_status != "AWAITING_APPROVAL":
            raise ProposalStateConflictError(f"Proposal is already in state {row.lifecycle_status}.")

        proposal = RepairProposal.model_validate_json(row.proposal_json, strict=True)
        if proposal.proposal_hash != compute_proposal_hash(proposal) or proposal.proposal_hash != row.proposal_hash:
            raise ProposalStateConflictError("Proposal integrity check failed.")

        orig_workflow = self._store.get_workflow_revision(row.original_revision_id)
        record = self._store.approval_store.issue_decision(
            proposal,
            decision,
            original_workflow=orig_workflow,
            policy=self._policy,
        )
        if decision == "APPROVE":
            self._vault.put(record)

        updated_row = self._store.get_repair_proposal_record(proposal_id)
        lifecycle = updated_row.lifecycle_status if updated_row is not None else ("APPROVED" if decision == "APPROVE" else "DENIED")
        return ApprovalSummaryResponse(
            approval_id=record.approval_id,
            proposal_id=record.proposal_id,
            decision=record.decision,
            lifecycle_status=lifecycle,
            decided_at=record.decided_at,
            expires_at=record.expires_at,
        )
