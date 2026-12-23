"""Strict Pydantic API transport schemas for durable audit history."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class AuditEventItem(BaseModel):
    """Sanitized append-only audit event record."""

    model_config = STRICT_API_CONFIG

    event_id: int
    event_type: str
    workflow_id: str | None
    revision_id: str | None
    run_id: str | None
    proposal_id: str | None
    approval_id: str | None
    verification_id: str | None
    detail: dict[str, Any]
    created_at: str


class AuditEventListResponse(BaseModel):
    """Paginated audit history response."""

    model_config = STRICT_API_CONFIG

    items: list[AuditEventItem]
    total: int
    limit: int
    offset: int
