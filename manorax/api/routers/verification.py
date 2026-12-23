"""Authenticated independent outcome verification API routes."""

from __future__ import annotations

from pathlib import Path as FsPath
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response, status

from manorax.api.config import AppConfig
from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.verification import VerificationDetailResponse
from manorax.api.security.dependencies import (
    AuthenticatedSession,
    require_authenticated_csrf,
    require_authenticated_session,
)
from manorax.api.services.orchestrator import RunNotFoundError
from manorax.api.services.verification_service import VerificationNotFoundError, VerificationService
from manorax.execution_schemas import RuntimePolicy
from manorax.store import ManoraxStore

router = APIRouter(tags=["verification"])

RunIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{4,64}$")]


def _apply_no_store(response: Response) -> None:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value


def _get_verification_service(request: Request) -> VerificationService:
    store: ManoraxStore | None = getattr(request.app.state, "store", None)
    cfg: AppConfig | None = getattr(request.app.state, "config", None)
    policy: RuntimePolicy | None = getattr(request.app.state, "runtime_policy", None)
    if store is None or cfg is None:
        raise HTTPException(status_code=500, detail="Verification service unavailable.")
    return VerificationService(store, FsPath(cfg.artifacts_dir), policy=policy)


@router.post("/runs/{run_id}/verify", response_model=VerificationDetailResponse)
def verify_run(
    run_id: RunIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    service: VerificationService = Depends(_get_verification_service),
) -> VerificationDetailResponse:
    _apply_no_store(response)
    try:
        detail, created = service.verify_run(run_id)
    except RunNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Run not found.") from exc
    response.status_code = status.HTTP_201_CREATED if created else status.HTTP_200_OK
    return detail


@router.get("/runs/{run_id}/verification", response_model=VerificationDetailResponse)
def get_run_verification(
    run_id: RunIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: VerificationService = Depends(_get_verification_service),
) -> VerificationDetailResponse:
    _apply_no_store(response)
    try:
        return service.get_verification_for_run(run_id)
    except VerificationNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Verification record not found.") from exc
