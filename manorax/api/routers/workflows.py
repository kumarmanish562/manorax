"""Authenticated workflow import, list, detail, and revision API routes."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Request, Response

from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.workflows import (
    ImportRecordingRequest,
    RevisionDetailResponse,
    RevisionListResponse,
    WorkflowDetailResponse,
    WorkflowListResponse,
)
from manorax.api.security.dependencies import (
    AuthenticatedSession,
    require_authenticated_csrf,
    require_authenticated_session,
)
from manorax.api.services.workflow_service import WorkflowNotFoundError, WorkflowService
from manorax.exceptions import (
    RecorderValidationError,
    WorkflowGenerationError,
    WorkflowValidationError,
)
from manorax.store import ManoraxStore

router = APIRouter(prefix="/workflows", tags=["workflows"])

WorkflowIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{2,64}$")]
RevisionIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_:-]{4,96}$")]


def _apply_no_store(response: Response) -> None:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value


def _get_workflow_service(request: Request) -> WorkflowService:
    store: ManoraxStore | None = getattr(request.app.state, "store", None)
    if store is None:
        raise HTTPException(status_code=500, detail="Workflow store unavailable.")
    return WorkflowService(store)


@router.post("/import", response_model=WorkflowDetailResponse)
def import_workflow_recording(
    payload: ImportRecordingRequest,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    service: WorkflowService = Depends(_get_workflow_service),
) -> WorkflowDetailResponse:
    _apply_no_store(response)
    try:
        detail, created = service.import_recording(payload.session)
    except (RecorderValidationError, WorkflowValidationError) as exc:
        raise HTTPException(status_code=422, detail="Recording validation failed.") from exc
    except WorkflowGenerationError as exc:
        raise HTTPException(status_code=400, detail="Workflow generation failed.") from exc

    response.status_code = 201 if created else 200
    return detail


@router.get("", response_model=WorkflowListResponse)
def list_workflows(
    response: Response,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0, le=10000)] = 0,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: WorkflowService = Depends(_get_workflow_service),
) -> WorkflowListResponse:
    _apply_no_store(response)
    return service.list_workflows(limit=limit, offset=offset)


@router.get("/{workflow_id}", response_model=WorkflowDetailResponse)
def get_workflow_detail(
    workflow_id: WorkflowIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: WorkflowService = Depends(_get_workflow_service),
) -> WorkflowDetailResponse:
    _apply_no_store(response)
    try:
        return service.get_workflow_detail(workflow_id)
    except WorkflowNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Workflow not found.") from exc


@router.get("/{workflow_id}/revisions", response_model=RevisionListResponse)
def list_workflow_revisions(
    workflow_id: WorkflowIdPath,
    response: Response,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0, le=10000)] = 0,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: WorkflowService = Depends(_get_workflow_service),
) -> RevisionListResponse:
    _apply_no_store(response)
    try:
        return service.list_revisions(workflow_id, limit=limit, offset=offset)
    except WorkflowNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Workflow not found.") from exc


@router.get("/{workflow_id}/revisions/{revision_id}", response_model=RevisionDetailResponse)
def get_workflow_revision_detail(
    workflow_id: WorkflowIdPath,
    revision_id: RevisionIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: WorkflowService = Depends(_get_workflow_service),
) -> RevisionDetailResponse:
    _apply_no_store(response)
    try:
        return service.get_revision_detail(workflow_id, revision_id)
    except WorkflowNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Workflow revision not found.") from exc
