"""Schemas for P-EXP-006 controlled repair and P-EXP-007 explicit human approval."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from manorax.schemas import Workflow

STRICT_CONFIG = ConfigDict(extra="forbid", strict=True)


class CandidateObservation(BaseModel):
    """Bounded read-only metadata extracted for a candidate control."""

    model_config = STRICT_CONFIG

    locator_type: Literal["css_id"] = "css_id"
    locator_value: str = Field(pattern=r"^#[a-zA-Z0-9_-]{1,63}$")
    tag: str = Field(min_length=1, max_length=32)
    role: str | None = Field(default=None, max_length=32)
    label: str = Field(max_length=64)
    container_id: str | None = Field(default=None, max_length=64)
    match_count: int = Field(ge=0)
    visible: bool
    enabled: bool
    page_origin: str = Field(max_length=128)
    page_path: str = Field(max_length=64)
    page_variant: str = Field(max_length=32)


class HardGateResult(BaseModel):
    """Result of a single mandatory safety gate."""

    model_config = STRICT_CONFIG

    gate_name: str
    passed: bool
    reason: str | None = None


class ScoreBreakdown(BaseModel):
    """Authoritative 100-point deterministic repair scoring breakdown."""

    model_config = STRICT_CONFIG

    semantic_role_compatibility: int = Field(ge=0, le=20)
    intended_action_compatibility: int = Field(ge=0, le=25)
    approved_label_similarity: int = Field(ge=0, le=20)
    approved_container_context: int = Field(ge=0, le=15)
    locator_metadata_compatibility: int = Field(ge=0, le=10)
    visibility_and_enabled_state: int = Field(ge=0, le=10)
    total_score: int = Field(ge=0, le=100)


class ScoredCandidate(BaseModel):
    """Candidate observation paired with hard-gate and score results."""

    model_config = STRICT_CONFIG

    observation: CandidateObservation
    hard_gates: list[HardGateResult]
    all_hard_gates_passed: bool
    score_breakdown: ScoreBreakdown
    total_score: int = Field(ge=0, le=100)


class RepairProposal(BaseModel):
    """Immutable one-field locator repair proposal bound by canonical SHA-256."""

    model_config = STRICT_CONFIG

    schema_version: Literal["0.1.0"] = "0.1.0"
    proposal_id: str = Field(min_length=4, max_length=64)
    failed_run_id: str = Field(min_length=4, max_length=64)
    workflow_id: Literal["w01-report-download"]
    original_workflow_version: int = Field(ge=1)
    original_workflow_hash: str = Field(min_length=64, max_length=64)
    policy_id: Literal["w01-local-demo-v1"]
    policy_hash: str = Field(min_length=64, max_length=64)
    failed_step_id: Literal["step-4"]
    original_locator: Literal["#export-csv"]
    proposed_locator: Literal["#download-report"]
    candidate_workflow_hash: str = Field(min_length=64, max_length=64)
    score: int = Field(ge=80, le=100)
    score_breakdown: ScoreBreakdown
    next_best_score: int | None = None
    separation_margin: int | None = None
    hard_gates: list[HardGateResult]
    created_at: str = Field(min_length=10, max_length=64)
    expires_at: str = Field(min_length=10, max_length=64)
    status: Literal["AWAITING_APPROVAL"] = "AWAITING_APPROVAL"
    proposal_hash: str = Field(min_length=64, max_length=64)


class RepairedWorkflowCandidate(BaseModel):
    """Distinct candidate revision linked to original workflow and repair proposal."""

    model_config = STRICT_CONFIG

    workflow: Workflow
    parent_workflow_hash: str = Field(min_length=64, max_length=64)
    repair_proposal_id: str = Field(min_length=4, max_length=64)
    status: Literal["PROPOSED", "VERIFICATION_PENDING"] = "PROPOSED"


class RepairEvaluationResult(BaseModel):
    """Outcome of candidate discovery, hard gates, scoring, and abstention."""

    model_config = STRICT_CONFIG

    outcome: Literal["PROPOSAL_CREATED", "NOT_ELIGIBLE", "AMBIGUOUS", "NO_CANDIDATE"]
    reason: str | None = None
    proposal: RepairProposal | None = None
    candidate_revision: RepairedWorkflowCandidate | None = None
    candidates: list[ScoredCandidate] = Field(default_factory=list)


ApprovalDecision = Literal["APPROVE", "DENY"]


class ApprovalRecord(BaseModel):
    """Explicit human authorization record bound to proposal, workflow, policy, and nonce."""

    model_config = STRICT_CONFIG

    schema_version: Literal["0.1.0"] = "0.1.0"
    approval_id: str = Field(min_length=4, max_length=64)
    proposal_id: str = Field(min_length=4, max_length=64)
    proposal_hash: str = Field(min_length=64, max_length=64)
    failed_run_id: str = Field(min_length=4, max_length=64)
    original_workflow_hash: str = Field(min_length=64, max_length=64)
    candidate_workflow_hash: str = Field(min_length=64, max_length=64)
    policy_hash: str = Field(min_length=64, max_length=64)
    intended_origin: str = Field(min_length=1, max_length=128)
    proposed_locator: str = Field(pattern=r"^#[a-zA-Z0-9_-]{1,63}$")
    decision: ApprovalDecision
    decided_at: str = Field(min_length=10, max_length=64)
    expires_at: str = Field(min_length=10, max_length=64)
    nonce: str = Field(min_length=16, max_length=128)
