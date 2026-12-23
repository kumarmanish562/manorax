"""Authenticated durable application job status API route."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response

from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.jobs import JobStatusResponse
from manorax.api.security.dependencies import AuthenticatedSession, require_authenticated_session
from manorax.api.services.orchestrator import ApplicationOrchestrator, RunNotFoundError

router = APIRouter(prefix="/jobs", tags=["jobs"])

JobIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{4,64}$")]


@router.get("/{job_id}", response_model=JobStatusResponse)
def get_job_status(
    job_id: JobIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    request: Request = None,  # type: ignore[assignment]
) -> JobStatusResponse:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value
    orchestrator: ApplicationOrchestrator | None = getattr(request.app.state, "orchestrator", None)
    if orchestrator is None:
        raise HTTPException(status_code=500, detail="Execution orchestrator unavailable.")
    try:
        return orchestrator.get_job_status(job_id)
    except RunNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Job not found.") from exc
