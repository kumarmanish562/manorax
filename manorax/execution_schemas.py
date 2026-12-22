"""Unified HRC-014 RunResult, RuntimePolicy, and failure classification schemas."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from manorax.schemas import SourceEventRef

STRICT_CONFIG = ConfigDict(extra="forbid", strict=True)

ExecutionStatus = Literal["ACTIONS_COMPLETED", "FAILED", "BLOCKED", "OUTCOME_UNKNOWN"]
StepStatus = Literal["pending", "running", "passed", "failed", "blocked", "outcome_unknown"]
DispatchState = Literal["not_dispatched", "dispatched_or_uncertain", "completed"]
FailureCode = Literal[
    "LOCATOR_NOT_FOUND",
    "LOCATOR_AMBIGUOUS",
    "ELEMENT_SEMANTICS_MISMATCH",
    "ELEMENT_NOT_VISIBLE",
    "ELEMENT_DISABLED",
    "UNSUPPORTED_LOCATOR",
    "UNAUTHORIZED_ORIGIN",
    "UNEXPECTED_REDIRECT",
    "POLICY_VIOLATION",
    "PRE_DISPATCH_TIMEOUT",
    "POST_DISPATCH_UNCERTAIN",
    "DOWNLOAD_FAILED",
    "WORKFLOW_INVALID",
    "PROVENANCE_MISMATCH",
    "APPROVAL_REQUIRED",
    "APPROVAL_DENIED",
    "APPROVAL_EXPIRED",
    "APPROVAL_REUSED",
    "APPROVAL_MISMATCH",
]


class LocatorObservation(BaseModel):
    """Bounded synthetic locator inspection evidence without DOM/page text dumps."""

    model_config = STRICT_CONFIG

    locator_type: str
    locator_value: str
    match_count: int = Field(ge=0)
    observed_tag: str | None = None
    observed_role: str | None = None
    visible: bool | None = None
    enabled: bool | None = None


class StepResult(BaseModel):
    """Per-step execution and failure classification record."""

    model_config = STRICT_CONFIG

    step_id: str
    action: Literal["navigate", "select_option", "download"]
    locator: str | None = None
    status: StepStatus
    dispatch_state: DispatchState
    failure_code: FailureCode | None = None
    reason: str | None = None
    source_events: list[SourceEventRef] = Field(default_factory=list)
    locator_observation: LocatorObservation | None = None


class ArtifactRef(BaseModel):
    """Downloaded artifact metadata with SHA-256 integrity."""

    model_config = STRICT_CONFIG

    artifact_id: Literal["report"]
    relative_path: str
    size_bytes: int = Field(ge=0)
    sha256: str = Field(min_length=64, max_length=64)


class RuntimePolicy(BaseModel):
    """Independent trusted execution policy (never derived from workflow JSON)."""

    model_config = STRICT_CONFIG

    policy_id: Literal["w01-local-demo-v1"] = "w01-local-demo-v1"
    allowed_origin: str = "http://127.0.0.1:8765"
    allowed_path: str = "/reports"
    allowed_actions: tuple[str, ...] = ("navigate", "select_option", "download")
    allowed_locators: dict[str, tuple[str, str]] = Field(
        default_factory=lambda: {
            "#report-period": ("select", "combobox"),
            "#report-type": ("select", "combobox"),
            "#export-csv": ("button", "button"),
        }
    )
    repair_allowed_locators: dict[str, tuple[str, str]] = Field(
        default_factory=lambda: {
            "#download-report": ("button", "button"),
        }
    )
    allowed_select_values: dict[str, tuple[str, ...]] = Field(
        default_factory=lambda: {
            "#report-period": ("2026-11", "2026-12"),
            "#report-type": ("sales", "inventory"),
        }
    )
    preflight_timeout_ms: int = Field(default=1000, ge=100, le=10000)
    action_timeout_ms: int = Field(default=3000, ge=100, le=30000)
    max_download_bytes: int = Field(default=1_048_576, ge=1024, le=10_485_760)


class RunResult(BaseModel):
    """Structured run outcome and failure evidence contract (HRC-014)."""

    model_config = STRICT_CONFIG

    schema_version: Literal["0.1.0"] = "0.1.0"
    run_id: str
    workflow_id: str
    workflow_version: int = Field(ge=1)
    workflow_hash: str = Field(min_length=64, max_length=64)
    policy_id: str
    policy_hash: str = Field(min_length=64, max_length=64)
    status: ExecutionStatus
    failed_step_id: str | None = None
    failure_code: FailureCode | None = None
    steps: list[StepResult]
    artifacts: list[ArtifactRef] = Field(default_factory=list)
    repair_proposal_id: str | None = None
    approval_id: str | None = None
    repair_eligible: bool = False
    repair_ineligibility_reason: str | None = None
