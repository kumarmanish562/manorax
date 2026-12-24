"""In-memory, bounded, concurrency-safe owner session and CSRF token manager."""

from __future__ import annotations

import hashlib
import hmac
import secrets
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


class SessionInvalidError(Exception):
    """Session is missing, expired, or revoked."""


class SessionLimitError(Exception):
    """Active session limit reached."""


@dataclass(frozen=True)
class SessionRecord:
    """Server-side metadata for an active authenticated session."""

    token_digest: str
    csrf_token: str
    csrf_digest: str
    expires_at_mono: float
    expires_at_utc: datetime


class SessionManager:
    """Thread-safe in-memory session store retaining only SHA-256 digests."""

    def __init__(
        self,
        ttl_seconds: int = 3600,
        max_sessions: int = 16,
        clock: Callable[[], float] | None = None,
        wall_clock: Callable[[], datetime] | None = None,
    ) -> None:
        self._ttl_seconds = ttl_seconds
        self._max_sessions = max_sessions
        self._clock = clock or time.monotonic
        self._wall_clock = wall_clock or (lambda: datetime.now(timezone.utc))
        self._lock = threading.Lock()
        self._sessions: dict[str, SessionRecord] = {}

    def _purge_expired_locked(self, now_mono: float) -> None:
        expired_keys = [key for key, rec in self._sessions.items() if now_mono > rec.expires_at_mono]
        for key in expired_keys:
            del self._sessions[key]

    def create_session(self) -> tuple[str, str, datetime]:
        """Create a fresh opaque session token and bound CSRF token."""
        session_token = secrets.token_urlsafe(32)
        csrf_token = secrets.token_urlsafe(32)
        token_digest = hashlib.sha256(session_token.encode("utf-8")).hexdigest()
        csrf_digest = hashlib.sha256(csrf_token.encode("utf-8")).hexdigest()

        with self._lock:
            now_mono = self._clock()
            self._purge_expired_locked(now_mono)
            if len(self._sessions) >= self._max_sessions:
                raise SessionLimitError("Maximum active session limit reached.")
            expires_at_utc = self._wall_clock() + timedelta(seconds=self._ttl_seconds)
            self._sessions[token_digest] = SessionRecord(
                token_digest=token_digest,
                csrf_token=csrf_token,
                csrf_digest=csrf_digest,
                expires_at_mono=now_mono + float(self._ttl_seconds),
                expires_at_utc=expires_at_utc,
            )
        return session_token, csrf_token, expires_at_utc

    def validate_session(self, session_token: str) -> SessionRecord:
        """Verify that an opaque session token exists and has not expired."""
        if not session_token:
            raise SessionInvalidError("Missing session token.")
        token_digest = hashlib.sha256(session_token.encode("utf-8")).hexdigest()
        with self._lock:
            now_mono = self._clock()
            self._purge_expired_locked(now_mono)
            record = self._sessions.get(token_digest)
            if record is None:
                raise SessionInvalidError("Invalid or expired session.")
            return record

    def validate_csrf(self, session_token: str, csrf_token: str) -> SessionRecord:
        """Verify both session validity and session-bound CSRF token."""
        record = self.validate_session(session_token)
        if not csrf_token:
            raise SessionInvalidError("Missing CSRF token.")
        candidate_digest = hashlib.sha256(csrf_token.encode("utf-8")).hexdigest()
        if not hmac.compare_digest(candidate_digest, record.csrf_digest):
            raise SessionInvalidError("Invalid CSRF token.")
        return record

    def revoke_session(self, session_token: str) -> bool:
        """Invalidate a single session."""
        if not session_token:
            return False
        token_digest = hashlib.sha256(session_token.encode("utf-8")).hexdigest()
        with self._lock:
            return self._sessions.pop(token_digest, None) is not None

    def clear_all(self) -> None:
        """Invalidate all in-memory sessions (e.g., on shutdown)."""
        with self._lock:
            self._sessions.clear()

    def active_count(self) -> int:
        """Return number of non-expired active sessions."""
        with self._lock:
            self._purge_expired_locked(self._clock())
            return len(self._sessions)
