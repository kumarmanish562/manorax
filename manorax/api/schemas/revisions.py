"""Strict Pydantic API transport schemas for revision promotion and rollback."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class PromoteRevisionRequest(BaseModel):
    """Explicit owner promotion request for an independently VERIFIED candidate revision."""

    model_config = STRICT_API_CONFIG

    candidate_revision_id: str = Field(min_length=4, max_length=96, pattern=r"^[a-zA-Z0-9_:-]{4,96}$")
    verification_id: str = Field(min_length=4, max_length=64, pattern=r"^[a-zA-Z0-9_-]{4,64}$")
    expected_active_revision_id: str | None = Field(default=None, pattern=r"^[a-zA-Z0-9_:-]{4,96}$")
    confirm_promotion: Literal[True] = True


class RollbackRevisionRequest(BaseModel):
    """Explicit owner rollback request to a prior revision of the same workflow."""

    model_config = STRICT_API_CONFIG

    target_revision_id: str = Field(min_length=4, max_length=96, pattern=r"^[a-zA-Z0-9_:-]{4,96}$")
    reason: str = Field(min_length=3, max_length=256)
    expected_active_revision_id: str = Field(min_length=4, max_length=96, pattern=r"^[a-zA-Z0-9_:-]{4,96}$")
    confirm_rollback: Literal[True] = True
