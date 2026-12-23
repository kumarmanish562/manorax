"""Strict Pydantic API transport schemas for repair proposals and explicit human approval."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from manorax.repair_schemas import ApprovalDecision, HardGateResult, ScoreBreakdown

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class RepairProposalSummary(BaseModel):
    """Bounded repair proposal summary for list views."""

    model_config = STRICT_API_CONFIG

    proposal_id: str
    failed_run_id: str
    workflow_id: str
    original_revision_id: str
    candidate_revision_id: str
    original_locator: str
    proposed_locator: str
    score: int
    lifecycle_status: str
    created_at: str
    expires_at: str


class RepairProposalListResponse(BaseModel):
    """Paginated repair proposal list response."""

    model_config = STRICT_API_CONFIG

    items: list[RepairProposalSummary]
    total: int
    limit: int
    offset: int


class RepairProposalDetailResponse(BaseModel):
    """Detailed immutable repair proposal view (never exposes raw nonces or digests)."""

    model_config = STRICT_API_CONFIG

    proposal_id: str
    failed_run_id: str
    workflow_id: str
    original_revision_id: str
    candidate_revision_id: str
    original_workflow_version: int
    original_workflow_hash: str
    candidate_workflow_hash: str
    policy_id: str
    policy_hash: str
    failed_step_id: str
    original_locator: str
    proposed_locator: str
    score: int
    score_breakdown: ScoreBreakdown
    hard_gates: list[HardGateResult]
    proposal_hash: str
    lifecycle_status: str
    latest_approval_id: str | None = None
    latest_decision: str | None = None
    created_at: str
    expires_at: str


class ApprovalDecisionRequest(BaseModel):
    """Explicit human APPROVE or DENY decision payload."""

    model_config = STRICT_API_CONFIG

    decision: ApprovalDecision


class ApprovalSummaryResponse(BaseModel):
    """Sanitized approval decision summary (never exposes raw single-use nonce)."""

    model_config = STRICT_API_CONFIG

    approval_id: str
    proposal_id: str
    decision: ApprovalDecision
    lifecycle_status: str
    decided_at: str
    expires_at: str


class ExecuteRepairedRunRequest(BaseModel):
    """Explicit request to execute an approved repaired workflow revision."""

    model_config = STRICT_API_CONFIG

    approval_id: str = Field(min_length=4, max_length=64, pattern=r"^[a-zA-Z0-9_-]{4,64}$")
    confirm_execution: Literal[True] = True
