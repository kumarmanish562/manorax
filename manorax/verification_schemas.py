"""Verification schemas and independent W-01 outcome specification (P-EXP-008 & P-EXP-010)."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from decimal import Decimal
from typing import Final, Literal

from pydantic import BaseModel, ConfigDict, Field

STRICT_CONFIG = ConfigDict(extra="forbid", strict=True)

VerificationStatus = Literal["VERIFIED", "NOT_VERIFIED", "BLOCKED"]
CheckStatus = Literal["PASSED", "FAILED", "SKIPPED"]

VerificationFailureCode = Literal[
    "EXECUTION_NOT_COMPLETED",
    "PROVENANCE_UNTRUSTED",
    "WORKFLOW_PROVENANCE_MISMATCH",
    "POLICY_PROVENANCE_MISMATCH",
    "REPAIR_PROVENANCE_MISMATCH",
    "ARTIFACT_NOT_FOUND",
    "ARTIFACT_RUN_MISMATCH",
    "ARTIFACT_AMBIGUOUS",
    "ARTIFACT_PATH_INVALID",
    "ARTIFACT_INTEGRITY_MISMATCH",
    "FILE_SIZE_EXCEEDED",
    "CSV_ENCODING_INVALID",
    "CSV_PARSE_FAILED",
    "HEADER_MISMATCH",
    "ROW_COUNT_MISMATCH",
    "REPORT_IDENTITY_MISMATCH",
    "DUPLICATE_RECORD_KEY",
    "MISSING_RECORD",
    "UNEXPECTED_RECORD",
    "FIELD_VALUE_MISMATCH",
    "NUMERIC_VALUE_INVALID",
    "AGGREGATE_MISMATCH",
]


@dataclass(frozen=True, slots=True)
class ExpectedReportRecord:
    """Single immutable expected record in the independent W-01 oracle."""

    report_id: str
    period: str
    category: str
    region: str
    amount: Decimal


@dataclass(frozen=True, slots=True)
class OutcomeSpecification:
    """Independent business outcome specification decoupled from fixture generation."""

    spec_id: str
    spec_version: str
    expected_filename: str
    expected_headers: tuple[str, ...]
    expected_period: str
    expected_category: str
    expected_row_count: int
    expected_total_amount: Decimal
    expected_records: tuple[ExpectedReportRecord, ...]

    def canonical_hash(self) -> str:
        payload = {
            "spec_id": self.spec_id,
            "spec_version": self.spec_version,
            "expected_filename": self.expected_filename,
            "expected_headers": list(self.expected_headers),
            "expected_period": self.expected_period,
            "expected_category": self.expected_category,
            "expected_row_count": self.expected_row_count,
            "expected_total_amount": str(self.expected_total_amount),
            "expected_records": [
                {
                    "report_id": r.report_id,
                    "period": r.period,
                    "category": r.category,
                    "region": r.region,
                    "amount": str(r.amount),
                }
                for r in self.expected_records
            ],
        }
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


W01_OUTCOME_SPEC: Final[OutcomeSpecification] = OutcomeSpecification(
    spec_id="sales-2026-11",
    spec_version="0.1.0",
    expected_filename="sales-2026-11.csv",
    expected_headers=("report_id", "period", "category", "region", "amount"),
    expected_period="2026-11",
    expected_category="sales",
    expected_row_count=3,
    expected_total_amount=Decimal("37900"),
    expected_records=(
        ExpectedReportRecord("RPT-001", "2026-11", "sales", "North", Decimal("12500")),
        ExpectedReportRecord("RPT-002", "2026-11", "sales", "South", Decimal("9800")),
        ExpectedReportRecord("RPT-003", "2026-11", "sales", "West", Decimal("15600")),
    ),
)


class VerificationCheck(BaseModel):
    """Single named verification check result."""

    model_config = STRICT_CONFIG

    check_id: str
    status: CheckStatus
    detail: str | None = None


class VerificationResult(BaseModel):
    """Structured independent business outcome verification result."""

    model_config = STRICT_CONFIG

    schema_version: Literal["0.1.0"] = "0.1.0"
    verification_id: str = Field(min_length=4, max_length=64)
    run_id: str
    workflow_id: str
    workflow_version: int = Field(ge=1)
    workflow_hash: str = Field(min_length=64, max_length=64)
    policy_id: str
    policy_hash: str = Field(min_length=64, max_length=64)
    outcome_spec_id: str
    outcome_spec_version: str
    outcome_spec_hash: str = Field(min_length=64, max_length=64)
    artifact_id: str | None = None
    artifact_relative_path: str | None = None
    artifact_size_bytes: int | None = None
    artifact_sha256: str | None = None
    repair_proposal_id: str | None = None
    approval_id: str | None = None
    promotion_eligible: bool = False
    status: VerificationStatus
    failure_code: VerificationFailureCode | None = None
    failure_reason: str | None = None
    expected_row_count: int
    observed_row_count: int | None = None
    expected_total_amount: str
    observed_total_amount: str | None = None
    checks: list[VerificationCheck]
    verified_at: str = Field(min_length=10, max_length=64)
