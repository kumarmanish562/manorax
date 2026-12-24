"""Authenticated revision promotion and rollback API routes."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response

from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.revisions import PromoteRevisionRequest, RollbackRevisionRequest
from manorax.api.schemas.workflows import RevisionSummary
from manorax.api.security.dependencies import AuthenticatedSession, require_authenticated_csrf
from manorax.api.services.revision_management_service import RevisionManagementService
from manorax.api.services.workflow_service import WorkflowNotFoundError
from manorax.execution_schemas import RuntimePolicy
from manorax.store import ManoraxStore, PersistenceError

router = APIRouter(prefix="/workflows", tags=["revisions"])

WorkflowIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{2,64}$")]


def _apply_no_store(response: Response) -> None:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value


def _get_revision_service(request: Request) -> RevisionManagementService:
    store: ManoraxStore | None = getattr(request.app.state, "store", None)
    policy: RuntimePolicy | None = getattr(request.app.state, "runtime_policy", None)
    if store is None:
        raise HTTPException(status_code=500, detail="Revision service unavailable.")
    return RevisionManagementService(store, policy=policy)


@router.post("/{workflow_id}/promote", response_model=RevisionSummary)
def promote_revision(
    workflow_id: WorkflowIdPath,
    payload: PromoteRevisionRequest,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    service: RevisionManagementService = Depends(_get_revision_service),
) -> RevisionSummary:
    _apply_no_store(response)
    try:
        return service.promote(
            workflow_id=workflow_id,
            candidate_revision_id=payload.candidate_revision_id,
            verification_id=payload.verification_id,
            expected_active_revision_id=payload.expected_active_revision_id,
        )
    except WorkflowNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Workflow not found.") from exc
    except PersistenceError as exc:
        raise HTTPException(status_code=409, detail="Revision promotion rejected.") from exc


@router.post("/{workflow_id}/rollback", response_model=RevisionSummary)
def rollback_revision(
    workflow_id: WorkflowIdPath,
    payload: RollbackRevisionRequest,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    service: RevisionManagementService = Depends(_get_revision_service),
) -> RevisionSummary:
    _apply_no_store(response)
    try:
        return service.rollback(
            workflow_id=workflow_id,
            target_revision_id=payload.target_revision_id,
            reason=payload.reason,
            expected_active_revision_id=payload.expected_active_revision_id,
        )
    except WorkflowNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Workflow not found.") from exc
    except PersistenceError as exc:
        raise HTTPException(status_code=409, detail="Revision rollback rejected.") from exc
