"""Authenticated artifact metadata and COR-003-04 secure download API routes."""

from __future__ import annotations

from pathlib import Path as FsPath
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response

from manorax.api.config import AppConfig
from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.artifacts import ArtifactListResponse
from manorax.api.security.dependencies import AuthenticatedSession, require_authenticated_session
from manorax.api.services.artifact_service import (
    ArtifactNotFoundError,
    ArtifactSecurityError,
    ArtifactService,
)
from manorax.api.services.orchestrator import RunNotFoundError
from manorax.store import ManoraxStore

router = APIRouter(tags=["artifacts"])

RunIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{4,64}$")]
ArtifactIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{1,64}$")]


def _get_artifact_service(request: Request) -> ArtifactService:
    store: ManoraxStore | None = getattr(request.app.state, "store", None)
    cfg: AppConfig | None = getattr(request.app.state, "config", None)
    if store is None or cfg is None:
        raise HTTPException(status_code=500, detail="Artifact service unavailable.")
    return ArtifactService(store, FsPath(cfg.artifacts_dir))


@router.get("/runs/{run_id}/artifacts", response_model=ArtifactListResponse)
def list_run_artifacts(
    run_id: RunIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: ArtifactService = Depends(_get_artifact_service),
) -> ArtifactListResponse:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value
    try:
        return service.list_artifacts(run_id)
    except RunNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Run not found.") from exc


@router.get("/runs/{run_id}/artifacts/{artifact_id}")
def download_run_artifact(
    run_id: RunIdPath,
    artifact_id: ArtifactIdPath,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: ArtifactService = Depends(_get_artifact_service),
) -> Response:
    try:
        validated = service.load_artifact_for_download(run_id, artifact_id)
    except (RunNotFoundError, ArtifactNotFoundError) as exc:
        raise HTTPException(status_code=404, detail="Artifact not found.") from exc
    except ArtifactSecurityError as exc:
        raise HTTPException(status_code=403, detail="Artifact validation failed.") from exc

    headers = {
        **SECURITY_HEADERS,
        "Content-Disposition": f'attachment; filename="{validated.filename}"',
    }
    return Response(
        content=validated.content,
        media_type=validated.content_type,
        headers=headers,
    )
