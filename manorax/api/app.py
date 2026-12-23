"""FastAPI application factory and lifespan resource management (BUILD-001)."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from manorax.api.config import AppConfig
from manorax.api.errors import register_exception_handlers
from manorax.api.routers import system
from manorax.database import create_sqlite_engine, init_database
from manorax.store import ManoraxStore


def create_app(config: AppConfig | None = None) -> FastAPI:
    """Create an isolated FastAPI application instance with owned SQLite lifespan."""
    cfg = config if config is not None else AppConfig()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = create_sqlite_engine(
            cfg.db_path,
            busy_timeout_ms=cfg.busy_timeout_ms,
            enable_wal=cfg.enable_wal,
        )
        try:
            schema_version = init_database(engine)
            store = ManoraxStore(engine)
            app.state.config = cfg
            app.state.engine = engine
            app.state.store = store
            app.state.schema_version = schema_version
            yield
        finally:
            engine.dispose()

    app = FastAPI(
        title=cfg.app_name,
        version=cfg.app_version,
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        lifespan=lifespan,
    )
    app.include_router(system.router, prefix=cfg.api_prefix)
    register_exception_handlers(app)
    return app
