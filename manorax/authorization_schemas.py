"""Strict Pydantic schemas for Option B scoped promoted-revision execution authorization."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

STRICT_CONFIG = ConfigDict(extra="forbid", strict=True)

AuthorizationMode = Literal["V1_ORIGINAL", "SINGLE_USE_APPROVAL", "PROMOTED_REVISION"]


class PromotedExecutionAuthContext(BaseModel):
    """Request-bound, server-derived authorization context for promoted-revision execution."""

    model_config = STRICT_CONFIG

    authorization_mode: Literal["PROMOTED_REVISION"] = "PROMOTED_REVISION"
    authorization_id: str = Field(min_length=4, max_length=64)
    reservation_id: str = Field(min_length=4, max_length=64)
    job_id: str = Field(min_length=4, max_length=64)
    workflow_id: str = Field(min_length=2, max_length=64)
    revision_id: str = Field(min_length=4, max_length=96)
    workflow_hash: str = Field(min_length=64, max_length=64)
    policy_id: str = Field(min_length=1, max_length=64)
    policy_hash: str = Field(min_length=64, max_length=64)
    outcome_spec_id: str = Field(min_length=1, max_length=64)
    outcome_spec_hash: str = Field(min_length=64, max_length=64)
    request_auth_token: str = Field(min_length=16, max_length=128)
    repair_proposal_id: str = Field(min_length=4, max_length=64)
    historical_approval_id: str = Field(min_length=4, max_length=64)
    verification_id: str = Field(min_length=4, max_length=64)
