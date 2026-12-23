"""Versioned system router exposing non-sensitive health readiness."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Request, Response
from pydantic import BaseModel, ConfigDict

router = APIRouter(tags=["system"])


class HealthResponse(BaseModel):
    """Non-sensitive local readiness response."""

    model_config = ConfigDict(extra="forbid", strict=True)

    status: Literal["ok"] = "ok"
    schema_version: str


@router.get("/health", response_model=HealthResponse)
def get_health(request: Request, response: Response) -> HealthResponse:
    response.headers["Cache-Control"] = "no-store, Pragma: no-cache"
    response.headers["X-Content-Type-Options"] = "nosniff"
    schema_version = getattr(request.app.state, "schema_version", "unknown")
    return HealthResponse(status="ok", schema_version=str(schema_version))
