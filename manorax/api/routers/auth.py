"""Authentication lifecycle endpoints for owner bootstrap, session status, and logout."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, ConfigDict, Field

from manorax.api.config import AppConfig
from manorax.api.errors import SECURITY_HEADERS
from manorax.api.security.bootstrap import (
    BootstrapConsumedError,
    BootstrapError,
    BootstrapExpiredError,
    BootstrapLockedError,
    BootstrapManager,
)
from manorax.api.security.dependencies import (
    AuthenticatedSession,
    require_authenticated_csrf,
    require_authenticated_session,
)
from manorax.api.security.sessions import SessionLimitError, SessionManager

router = APIRouter(prefix="/auth", tags=["auth"])


class BootstrapRequest(BaseModel):
    """Single-use owner bootstrap credential payload."""

    model_config = ConfigDict(extra="forbid", strict=True)

    bootstrap_code: str = Field(min_length=1, max_length=256)


class SessionResponse(BaseModel):
    """Authenticated owner session response returned once on bootstrap."""

    model_config = ConfigDict(extra="forbid", strict=True)

    session_token: str
    csrf_token: str
    expires_at: datetime


class SessionStatusResponse(BaseModel):
    """Non-secret session status returned to authenticated callers (supports CSRF recovery)."""

    model_config = ConfigDict(extra="forbid", strict=True)

    authenticated: Literal[True] = True
    csrf_token: str
    expires_at: datetime


class LogoutResponse(BaseModel):
    """Session invalidation confirmation."""

    model_config = ConfigDict(extra="forbid", strict=True)

    status: Literal["invalidated"] = "invalidated"


def _apply_no_store_headers(response: Response) -> None:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value


@router.post("/bootstrap", response_model=SessionResponse)
def post_bootstrap(
    payload: BootstrapRequest,
    request: Request,
    response: Response,
) -> SessionResponse:
    _apply_no_store_headers(response)
    bootstrap_manager: BootstrapManager = request.app.state.bootstrap_manager
    session_manager: SessionManager = request.app.state.session_manager
    cfg: AppConfig = request.app.state.config

    try:
        bootstrap_manager.verify_and_consume(payload.bootstrap_code)
    except BootstrapLockedError as exc:
        raise HTTPException(status_code=429, detail="Bootstrap attempt limit exceeded.") from exc
    except (BootstrapConsumedError, BootstrapExpiredError, BootstrapError) as exc:
        raise HTTPException(status_code=401, detail="Invalid or expired bootstrap credential.") from exc

    try:
        session_token, csrf_token, expires_at = session_manager.create_session()
    except SessionLimitError as exc:
        raise HTTPException(status_code=429, detail="Maximum active session limit reached.") from exc

    response.set_cookie(
        key="manorax_session",
        value=session_token,
        max_age=cfg.session_ttl_seconds,
        path="/api/v1",
        httponly=True,
        samesite="strict",
        secure=cfg.cookie_secure,
    )
    return SessionResponse(
        session_token=session_token,
        csrf_token=csrf_token,
        expires_at=expires_at,
    )


@router.get("/session", response_model=SessionStatusResponse)
def get_session_status(
    response: Response,
    session: AuthenticatedSession = Depends(require_authenticated_session),
) -> SessionStatusResponse:
    _apply_no_store_headers(response)
    return SessionStatusResponse(
        authenticated=True,
        csrf_token=session.csrf_token,
        expires_at=session.expires_at_utc,
    )


@router.post("/logout", response_model=LogoutResponse)
def post_logout(
    request: Request,
    response: Response,
    session: AuthenticatedSession = Depends(require_authenticated_csrf),
) -> LogoutResponse:
    _apply_no_store_headers(response)
    session_manager: SessionManager = request.app.state.session_manager
    session_manager.revoke_session(session.raw_token)
    response.delete_cookie(
        key="manorax_session",
        path="/api/v1",
        httponly=True,
        samesite="strict",
    )
    return LogoutResponse(status="invalidated")
