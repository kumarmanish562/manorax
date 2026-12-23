"""Typed, side-effect-free application configuration for MANORAX FastAPI control plane."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

ALLOWED_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})


class AppConfig(BaseModel):
    """Validated local-only application configuration."""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    app_name: str = Field(default="MANORAX Control Plane", min_length=1, max_length=128)
    app_version: str = Field(default="0.1.0", min_length=1, max_length=32)
    api_prefix: Literal["/api/v1"] = "/api/v1"
    host: str = "127.0.0.1"
    port: int = Field(default=8000, ge=1, le=65535)
    db_path: Path | str = Path("runtime/manorax.db")
    busy_timeout_ms: int = Field(default=5000, ge=100, le=30000)
    enable_wal: bool = True

    @field_validator("host")
    @classmethod
    def validate_loopback_host(cls, value: str) -> str:
        normalized = value.strip().lower()
        if normalized not in ALLOWED_LOOPBACK_HOSTS:
            raise ValueError(f"Unsupported non-loopback host {value!r}; expected one of {sorted(ALLOWED_LOOPBACK_HOSTS)}.")
        return normalized

    @field_validator("db_path")
    @classmethod
    def validate_db_path(cls, value: Path | str) -> Path | str:
        if isinstance(value, str) and value == ":memory:":
            return value
        path_obj = Path(value)
        if ".." in path_obj.parts:
            raise ValueError("db_path must not contain parent-directory traversal.")
        return path_obj
