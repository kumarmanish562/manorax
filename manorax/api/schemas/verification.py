"""Strict Pydantic API transport schemas for independent outcome verification."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from manorax.verification_schemas import VerificationCheck, VerificationFailureCode, VerificationStatus

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class VerificationDetailResponse(BaseModel):
    """Sanitized independent business outcome verification evidence."""

    model_config = STRICT_API_CONFIG

    verification_id: str
    run_id: str
    workflow_id: str
    workflow_version: int
    workflow_hash: str
    policy_id: str
    policy_hash: str
    outcome_spec_id: str
    outcome_spec_version: str
    outcome_spec_hash: str
    artifact_id: str | None
    artifact_relative_path: str | None
    artifact_size_bytes: int | None
    artifact_sha256: str | None
    repair_proposal_id: str | None
    approval_id: str | None
    promotion_eligible: bool
    status: VerificationStatus
    failure_code: VerificationFailureCode | None
    failure_reason: str | None
    expected_row_count: int
    observed_row_count: int | None
    expected_total_amount: str
    observed_total_amount: str | None
    checks: list[VerificationCheck]
    verified_at: str
