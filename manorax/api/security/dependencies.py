"""Reusable FastAPI authorization dependencies for protected GET and mutating endpoints."""

from __future__ import annotations

import hmac
from dataclasses import dataclass
from datetime import datetime

from fastapi import HTTPException, Request

from manorax.api.security.sessions import SessionInvalidError, SessionManager


@dataclass(frozen=True)
class AuthenticatedSession:
    """Validated owner session context injected into protected route handlers."""

    raw_token: str
    csrf_token: str
    expires_at_utc: datetime


def _extract_session_token(request: Request) -> str:
    header_token = request.headers.get("x-manorax-token")
    cookie_token = request.cookies.get("manorax_session")
    if header_token and cookie_token and not hmac.compare_digest(header_token, cookie_token):
        raise HTTPException(status_code=401, detail="Conflicting session credentials.")
    token = header_token or cookie_token
    if not token:
        raise HTTPException(status_code=401, detail="Authentication required.")
    return token


def require_authenticated_session(request: Request) -> AuthenticatedSession:
    """Require a valid, non-expired, non-revoked owner session."""
    session_manager: SessionManager | None = getattr(request.app.state, "session_manager", None)
    if session_manager is None:
        raise HTTPException(status_code=500, detail="Session manager unavailable.")
    token = _extract_session_token(request)
    try:
        record = session_manager.validate_session(token)
    except SessionInvalidError as exc:
        raise HTTPException(status_code=401, detail="Authentication required.") from exc
    return AuthenticatedSession(
        raw_token=token,
        csrf_token=record.csrf_token,
        expires_at_utc=record.expires_at_utc,
    )


def require_authenticated_csrf(request: Request) -> AuthenticatedSession:
    """Require a valid owner session plus matching session-bound X-CSRF-Token."""
    session_manager: SessionManager | None = getattr(request.app.state, "session_manager", None)
    if session_manager is None:
        raise HTTPException(status_code=500, detail="Session manager unavailable.")
    token = _extract_session_token(request)
    csrf_token = request.headers.get("x-csrf-token", "")
    try:
        record = session_manager.validate_csrf(token, csrf_token)
    except SessionInvalidError as exc:
        if not csrf_token:
            raise HTTPException(status_code=403, detail="CSRF token required.") from exc
        # Distinguish missing/invalid session from CSRF mismatch cleanly
        try:
            session_manager.validate_session(token)
        except SessionInvalidError as sess_exc:
            raise HTTPException(status_code=401, detail="Authentication required.") from sess_exc
        raise HTTPException(status_code=403, detail="CSRF validation failed.") from exc
    return AuthenticatedSession(
        raw_token=token,
        csrf_token=record.csrf_token,
        expires_at_utc=record.expires_at_utc,
    )
