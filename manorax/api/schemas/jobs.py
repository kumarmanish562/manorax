"""Strict Pydantic API transport schemas for durable application jobs."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class ExecutionJobResponse(BaseModel):
    """Accepted execution job response (202 Accepted)."""

    model_config = STRICT_API_CONFIG

    job_id: str
    status: str
    workflow_id: str
    revision_id: str


class JobStatusResponse(BaseModel):
    """Durable application job status for polling."""

    model_config = STRICT_API_CONFIG

    job_id: str
    job_type: str
    workflow_id: str
    revision_id: str
    run_id: str | None
    status: str
    error_code: str | None
    created_at: str
    updated_at: str
