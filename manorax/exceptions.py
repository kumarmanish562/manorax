"""Typed validation and generation exceptions for MANORAX."""

from __future__ import annotations


class ManoraxError(Exception):
    """Base exception for MANORAX domain errors."""

    def __init__(self, message: str, *, errors: list[str] | None = None) -> None:
        super().__init__(message)
        self.errors: list[str] = list(errors) if errors else [message]


class RecorderValidationError(ManoraxError):
    """Raised when a recorder-session payload fails strict schema validation."""


class WorkflowGenerationError(ManoraxError):
    """Raised when a valid recording does not satisfy W-01 generation rules."""


class WorkflowValidationError(ManoraxError):
    """Raised when a generated or loaded workflow fails strict schema validation."""
