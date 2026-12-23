"""FastAPI application factory and lifespan resource management (BUILD-001/002)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI

from manorax.api.config import AppConfig
from manorax.api.errors import register_exception_handlers
from manorax.api.routers import auth, system, workflows
from manorax.api.security.bootstrap import BootstrapManager
from manorax.api.security.middleware import LocalSecurityMiddleware
from manorax.api.security.sessions import SessionManager
from manorax.database import create_sqlite_engine, init_database
from manorax.store import ManoraxStore


def create_app(
    config: AppConfig | None = None,
    *,
    clock: Callable[[], float] | None = None,
    wall_clock: Callable[[], datetime] | None = None,
    bootstrap_sink: Callable[[str, int], None] | None = None,
) -> FastAPI:
    """Create an isolated FastAPI application instance with owned SQLite and security lifespans."""
    cfg = config if config is not None else AppConfig()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = create_sqlite_engine(
            cfg.db_path,
            busy_timeout_ms=cfg.busy_timeout_ms,
            enable_wal=cfg.enable_wal,
        )
        bootstrap_manager = BootstrapManager(
            ttl_seconds=cfg.bootstrap_ttl_seconds,
            max_attempts=cfg.bootstrap_max_attempts,
            clock=clock,
        )
        session_manager = SessionManager(
            ttl_seconds=cfg.session_ttl_seconds,
            max_sessions=cfg.max_sessions,
            clock=clock,
            wall_clock=wall_clock,
        )
        try:
            schema_version = init_database(engine)
            store = ManoraxStore(engine)
            app.state.config = cfg
            app.state.engine = engine
            app.state.store = store
            app.state.schema_version = schema_version
            app.state.bootstrap_manager = bootstrap_manager
            app.state.session_manager = session_manager
            bootstrap_manager.issue_startup_code(sink=bootstrap_sink)
            yield
        finally:
            session_manager.clear_all()
            bootstrap_manager.invalidate()
            engine.dispose()

    app = FastAPI(
        title=cfg.app_name,
        version=cfg.app_version,
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        lifespan=lifespan,
    )
    app.add_middleware(LocalSecurityMiddleware, config=cfg)
    app.include_router(system.router, prefix=cfg.api_prefix)
    app.include_router(auth.router, prefix=cfg.api_prefix)
    app.include_router(workflows.router, prefix=cfg.api_prefix)
    register_exception_handlers(app)
    return app
