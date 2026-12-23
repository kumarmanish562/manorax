"""Strict Pydantic API transport schemas for artifact metadata."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict

STRICT_API_CONFIG = ConfigDict(extra="forbid", strict=True)


class ArtifactMetadataItem(BaseModel):
    """Sanitized artifact metadata without internal filesystem paths."""

    model_config = STRICT_API_CONFIG

    artifact_id: str
    run_id: str
    display_filename: str
    content_type: str
    size_bytes: int
    sha256: str
    created_at: str


class ArtifactListResponse(BaseModel):
    """Artifact metadata list for a run."""

    model_config = STRICT_API_CONFIG

    items: list[ArtifactMetadataItem]
    total: int
