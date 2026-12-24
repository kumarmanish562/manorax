"""Strict Pydantic API transport schemas for workflow import, listing, detail, and revisions."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict

from manorax.schemas import CsvVerificationConfig, WorkflowMetadata

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class ImportRecordingRequest(BaseModel):
    """Strict wrapper for Chrome MV3 recorder export JSON import."""

    model_config = STRICT_API_CONFIG

    session: dict[str, Any]


class WorkflowSummary(BaseModel):
    """Bounded workflow summary for list endpoints."""

    model_config = STRICT_API_CONFIG

    workflow_id: str
    name: str
    active_revision_id: str | None
    active_version: int | None
    active_lifecycle_status: str | None
    created_at: str


class WorkflowListResponse(BaseModel):
    """Paginated workflow list response."""

    model_config = STRICT_API_CONFIG

    items: list[WorkflowSummary]
    total: int
    limit: int
    offset: int


class WorkflowStepSummary(BaseModel):
    """Sanitized workflow step representation."""

    model_config = STRICT_API_CONFIG

    id: str
    action: str
    url: str | None = None
    locator: str | None = None
    value: str | None = None
    artifact_id: str | None = None
    source_event_ids: list[str]


class WorkflowDetailResponse(BaseModel):
    """Detailed workflow view backed by active revision state."""

    model_config = STRICT_API_CONFIG

    workflow_id: str
    name: str
    schema_version: str
    active_revision_id: str | None
    active_version: int | None
    active_lifecycle_status: str | None
    active_workflow_hash: str | None
    source_session_id: str
    allowed_origins: list[str]
    steps: list[WorkflowStepSummary]
    verification: CsvVerificationConfig
    metadata: WorkflowMetadata
    created_at: str


class RevisionSummary(BaseModel):
    """Bounded revision summary for revision list endpoints."""

    model_config = STRICT_API_CONFIG

    revision_id: str
    workflow_id: str
    version: int
    workflow_hash: str
    parent_revision_id: str | None
    repair_proposal_id: str | None
    lifecycle_status: str
    created_at: str


class RevisionListResponse(BaseModel):
    """Paginated revision list response."""

    model_config = STRICT_API_CONFIG

    items: list[RevisionSummary]
    total: int
    limit: int
    offset: int


class RevisionDetailResponse(BaseModel):
    """Detailed immutable workflow revision view."""

    model_config = STRICT_API_CONFIG

    revision_id: str
    workflow_id: str
    version: int
    workflow_hash: str
    parent_revision_id: str | None
    repair_proposal_id: str | None
    lifecycle_status: str
    source_session_id: str
    allowed_origins: list[str]
    steps: list[WorkflowStepSummary]
    verification: CsvVerificationConfig
    metadata: WorkflowMetadata
    created_at: str
