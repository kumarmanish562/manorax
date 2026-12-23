"""Consistent, sanitized JSON error envelope and FastAPI exception handlers."""

from __future__ import annotations

import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict
from starlette.exceptions import HTTPException as StarletteHTTPException

from manorax.database import SchemaVersionError
from manorax.store import ExecutionBusyError, PersistenceConflictError, PersistenceError

SECURITY_HEADERS = {
    "Cache-Control": "no-store",
    "Pragma": "no-cache",
    "X-Content-Type-Options": "nosniff",
}


class ErrorResponse(BaseModel):
    """Sanitized error payload returned for all 4xx/5xx API errors."""

    model_config = ConfigDict(extra="forbid", strict=True)

    error_code: str
    message: str
    request_id: str
    details: list[str] | None = None


def sanitized_error_response(
    status_code: int,
    error_code: str,
    message: str,
    details: list[str] | None = None,
) -> JSONResponse:
    """Build a sanitized ErrorResponse JSONResponse with no-store and nosniff headers."""
    payload = ErrorResponse(
        error_code=error_code,
        message=message,
        request_id=f"req-{uuid.uuid4().hex[:12]}",
        details=details,
    )
    return JSONResponse(
        status_code=status_code,
        content=payload.model_dump(mode="json"),
        headers=SECURITY_HEADERS,
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register sanitized exception handlers without exposing stack traces or sensitive input."""

    @app.exception_handler(StarletteHTTPException)
    async def _http_exception_handler(_request: Request, exc: StarletteHTTPException) -> JSONResponse:
        code_map = {
            400: "VALIDATION_ERROR",
            401: "AUTHORIZATION_FAILED",
            403: "AUTHORIZATION_FAILED",
            404: "NOT_FOUND",
            409: "CONFLICT",
            413: "PAYLOAD_TOO_LARGE",
            429: "RATE_LIMITED",
        }
        error_code = code_map.get(exc.status_code, "HTTP_ERROR")
        message = exc.detail if isinstance(exc.detail, str) else "Request could not be processed."
        return sanitized_error_response(exc.status_code, error_code, message)

    @app.exception_handler(RequestValidationError)
    async def _validation_exception_handler(_request: Request, exc: RequestValidationError) -> JSONResponse:
        # Report field locations and safe types only; never echo raw input values.
        safe_details = [
            f"{'.'.join(str(part) for part in err.get('loc', ()))}: {err.get('type', 'invalid')}"
            for err in exc.errors()
        ]
        return sanitized_error_response(422, "VALIDATION_ERROR", "Request validation failed.", details=safe_details)

    @app.exception_handler(ExecutionBusyError)
    async def _execution_busy_handler(_request: Request, _exc: ExecutionBusyError) -> JSONResponse:
        return sanitized_error_response(409, "EXECUTION_BUSY", "Another execution is currently active or locked.")

    @app.exception_handler(PersistenceConflictError)
    async def _conflict_handler(_request: Request, _exc: PersistenceConflictError) -> JSONResponse:
        return sanitized_error_response(409, "CONFLICT", "Resource state conflict.")

    @app.exception_handler(PersistenceError)
    async def _persistence_handler(_request: Request, _exc: PersistenceError) -> JSONResponse:
        return sanitized_error_response(500, "INTERNAL_ERROR", "Persistence operation failed.")

    @app.exception_handler(SchemaVersionError)
    async def _schema_handler(_request: Request, _exc: SchemaVersionError) -> JSONResponse:
        return sanitized_error_response(500, "INTERNAL_ERROR", "Database schema compatibility error.")

    @app.exception_handler(Exception)
    async def _unhandled_exception_handler(_request: Request, _exc: Exception) -> JSONResponse:
        return sanitized_error_response(500, "INTERNAL_ERROR", "An internal error occurred.")
