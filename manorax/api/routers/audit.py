"""Authenticated append-only audit history API route."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response

from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.audit import AuditEventListResponse
from manorax.api.security.dependencies import AuthenticatedSession, require_authenticated_session
from manorax.api.services.revision_management_service import RevisionManagementService
from manorax.store import ManoraxStore

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("", response_model=AuditEventListResponse)
def list_audit_events(
    response: Response,
    workflow_id: Annotated[str | None, Query(pattern=r"^[a-zA-Z0-9_-]{2,64}$")] = None,
    run_id: Annotated[str | None, Query(pattern=r"^[a-zA-Z0-9_-]{4,64}$")] = None,
    event_type: Annotated[str | None, Query(pattern=r"^[A-Z0-9_]{2,64}$")] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0, le=10000)] = 0,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    request: Request = None,  # type: ignore[assignment]
) -> AuditEventListResponse:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value
    store: ManoraxStore | None = getattr(request.app.state, "store", None)
    if store is None:
        raise HTTPException(status_code=500, detail="Audit store unavailable.")
    service = RevisionManagementService(store)
    return service.list_audit(
        workflow_id=workflow_id,
        run_id=run_id,
        event_type=event_type,
        limit=limit,
        offset=offset,
    )
