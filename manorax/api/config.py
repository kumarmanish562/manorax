"""Typed, side-effect-free application configuration for MANORAX FastAPI control plane."""

from __future__ import annotations

import ipaddress
from pathlib import Path
from typing import Literal
from urllib.parse import urlparse

from pydantic import BaseModel, ConfigDict, Field, field_validator

ALLOWED_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
DEFAULT_TRUSTED_ORIGINS = (
    "http://127.0.0.1:8000",
    "http://localhost:8000",
    "http://127.0.0.1:5173",
    "http://localhost:5173",
)


class AppConfig(BaseModel):
    """Validated local-only application configuration."""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    app_name: str = Field(default="MANORAX Control Plane", min_length=1, max_length=128)
    app_version: str = Field(default="0.1.0", min_length=1, max_length=32)
    api_prefix: Literal["/api/v1"] = "/api/v1"
    host: str = "127.0.0.1"
    port: int = Field(default=8000, ge=1, le=65535)
    db_path: Path | str = Path("runtime/manorax.db")
    artifacts_dir: Path = Path("runtime/artifacts")
    busy_timeout_ms: int = Field(default=5000, ge=100, le=30000)
    enable_wal: bool = True
    execution_timeout_seconds: int = Field(default=30, ge=1, le=300)
    max_queued_jobs: int = Field(default=1, ge=1, le=10)

    # Security & session configuration (BUILD-002 / COR-003-01)
    trusted_hosts: tuple[str, ...] = ("127.0.0.1", "localhost")
    trusted_origins: tuple[str, ...] = DEFAULT_TRUSTED_ORIGINS
    bootstrap_ttl_seconds: int = Field(default=120, ge=10, le=900)
    bootstrap_max_attempts: int = Field(default=5, ge=1, le=20)
    session_ttl_seconds: int = Field(default=3600, ge=60, le=86400)
    max_sessions: int = Field(default=16, ge=1, le=128)
    max_request_body_bytes: int = Field(default=262144, ge=1024, le=4194304)
    cookie_secure: bool = False

    @field_validator("host")
    @classmethod
    def validate_loopback_host(cls, value: str) -> str:
        normalized = value.strip().lower()
        if normalized not in ALLOWED_LOOPBACK_HOSTS:
            raise ValueError(
                f"Unsupported non-loopback host {value!r}; expected one of {sorted(ALLOWED_LOOPBACK_HOSTS)}."
            )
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

    @field_validator("artifacts_dir")
    @classmethod
    def validate_artifacts_dir(cls, value: Path) -> Path:
        if ".." in value.parts:
            raise ValueError("artifacts_dir must not contain parent-directory traversal.")
        return value

    @field_validator("trusted_hosts")
    @classmethod
    def validate_trusted_hosts(cls, value: tuple[str, ...]) -> tuple[str, ...]:
        if not value:
            raise ValueError("trusted_hosts must not be empty.")
        normalized: list[str] = []
        for item in value:
            host = item.strip().lower()
            if not host or "*" in host or "/" in host or ":" in host:
                raise ValueError(f"Invalid trusted host entry: {item!r}.")
            if host not in ALLOWED_LOOPBACK_HOSTS:
                raise ValueError(f"Only loopback hostnames are permitted in trusted_hosts, got {item!r}.")
            normalized.append(host)
        return tuple(dict.fromkeys(normalized))

    @field_validator("trusted_origins")
    @classmethod
    def validate_trusted_origins(cls, value: tuple[str, ...]) -> tuple[str, ...]:
        normalized: list[str] = []
        for item in value:
            origin = item.strip()
            if not origin or "*" in origin or origin.endswith("/"):
                raise ValueError(f"Invalid trusted origin: {item!r}.")
            parsed = urlparse(origin)
            if parsed.scheme not in {"http", "https", "chrome-extension"}:
                raise ValueError(f"Unsupported origin scheme in {item!r}.")
            if not parsed.netloc or parsed.path or parsed.params or parsed.query or parsed.fragment:
                raise ValueError(f"Trusted origin must contain only scheme and host[:port], got {item!r}.")
            if parsed.scheme in {"http", "https"}:
                hostname = (parsed.hostname or "").lower()
                try:
                    is_loopback_ip = ipaddress.ip_address(hostname).is_loopback
                except ValueError:
                    is_loopback_ip = False
                if hostname not in ALLOWED_LOOPBACK_HOSTS and not is_loopback_ip:
                    raise ValueError(f"HTTP/HTTPS trusted origin must be loopback, got {item!r}.")
            normalized.append(f"{parsed.scheme}://{parsed.netloc.lower()}")
        return tuple(dict.fromkeys(normalized))
