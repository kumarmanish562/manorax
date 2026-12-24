"""Owner-controlled, single-use, short-lived terminal bootstrap credential manager."""

from __future__ import annotations

import hashlib
import hmac
import secrets
import sys
import threading
import time
from collections.abc import Callable


class BootstrapError(Exception):
    """Base error for owner bootstrap validation failures."""


class BootstrapInvalidError(BootstrapError):
    """Bootstrap credential did not match."""


class BootstrapExpiredError(BootstrapError):
    """Bootstrap credential has expired."""


class BootstrapConsumedError(BootstrapError):
    """Bootstrap credential was already consumed."""


class BootstrapLockedError(BootstrapError):
    """Maximum failed bootstrap attempts exceeded."""


def deliver_bootstrap_to_terminal(code: str, ttl_seconds: int) -> None:
    """Write one-time owner bootstrap credential directly to stdout (not application logs)."""
    sys.stdout.write(
        f"\n[MANORAX OWNER BOOTSTRAP] One-time bootstrap code (expires in {ttl_seconds}s): {code}\n"
    )
    sys.stdout.flush()


class BootstrapManager:
    """Thread-safe, digest-only, single-use bootstrap credential verifier."""

    def __init__(
        self,
        ttl_seconds: int = 120,
        max_attempts: int = 5,
        clock: Callable[[], float] | None = None,
    ) -> None:
        self._ttl_seconds = ttl_seconds
        self._max_attempts = max_attempts
        self._clock = clock or time.monotonic
        self._lock = threading.Lock()
        self._code_digest: str | None = None
        self._expires_at: float = 0.0
        self._consumed: bool = False
        self._failed_attempts: int = 0

    def issue_startup_code(self, sink: Callable[[str, int], None] | None = None) -> None:
        """Generate a single-use bootstrap code, retain only its SHA-256 digest, and deliver once."""
        code = secrets.token_urlsafe(32)
        digest = hashlib.sha256(code.encode("utf-8")).hexdigest()
        with self._lock:
            self._code_digest = digest
            self._expires_at = self._clock() + float(self._ttl_seconds)
            self._consumed = False
            self._failed_attempts = 0
        delivery = sink or deliver_bootstrap_to_terminal
        delivery(code, self._ttl_seconds)

    def verify_and_consume(self, candidate_code: str) -> None:
        """Atomically verify and consume the single-use owner bootstrap credential."""
        if not candidate_code:
            raise BootstrapInvalidError("Invalid bootstrap credential.")
        candidate_digest = hashlib.sha256(candidate_code.encode("utf-8")).hexdigest()
        with self._lock:
            if self._code_digest is None:
                raise BootstrapInvalidError("Bootstrap credential not initialized.")
            if self._consumed:
                raise BootstrapConsumedError("Bootstrap credential already consumed.")
            if self._failed_attempts >= self._max_attempts:
                raise BootstrapLockedError("Bootstrap attempt limit exceeded; restart server to re-issue.")
            if self._clock() > self._expires_at:
                raise BootstrapExpiredError("Bootstrap credential expired; restart server to re-issue.")
            if not hmac.compare_digest(candidate_digest, self._code_digest):
                self._failed_attempts += 1
                raise BootstrapInvalidError("Invalid bootstrap credential.")
            self._consumed = True

    def invalidate(self) -> None:
        """Clear stored bootstrap digest on shutdown."""
        with self._lock:
            self._code_digest = None
            self._consumed = True
