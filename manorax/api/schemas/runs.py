"""Strict Pydantic API transport schemas for workflow execution runs."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class ExecuteWorkflowRequest(BaseModel):
    """Explicit workflow execution request."""

    model_config = STRICT_API_CONFIG

    revision_id: str | None = Field(default=None, pattern=r"^[a-zA-Z0-9_:-]{4,96}$")


class RunSummary(BaseModel):
    """Bounded execution run summary."""

    model_config = STRICT_API_CONFIG

    run_id: str
    workflow_id: str
    revision_id: str
    status: str
    failed_step_id: str | None
    failure_code: str | None
    created_at: str


class RunListResponse(BaseModel):
    """Paginated run list response."""

    model_config = STRICT_API_CONFIG

    items: list[RunSummary]
    total: int
    limit: int
    offset: int


class StepSummary(BaseModel):
    """Sanitized step execution outcome."""

    model_config = STRICT_API_CONFIG

    step_id: str
    action: str
    locator: str | None
    status: str
    dispatch_state: str
    failure_code: str | None
    reason: str | None


class ArtifactSummary(BaseModel):
    """Non-filesystem artifact metadata summary."""

    model_config = STRICT_API_CONFIG

    artifact_id: str
    relative_path: str
    size_bytes: int
    sha256: str


class RunDetailResponse(BaseModel):
    """Detailed execution run view without exposing internal filesystem paths."""

    model_config = STRICT_API_CONFIG

    run_id: str
    workflow_id: str
    revision_id: str
    workflow_version: int
    workflow_hash: str
    policy_id: str
    status: str
    failed_step_id: str | None
    failure_code: str | None
    steps: list[StepSummary]
    artifacts: list[ArtifactSummary]
    repair_eligible: bool
    repair_ineligibility_reason: str | None
    created_at: str
