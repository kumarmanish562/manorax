"""FastAPI application factory and lifespan resource management (BUILD-001/002)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from datetime import datetime
import os
from pathlib import Path

from fastapi import FastAPI

from manorax.api.config import AppConfig
from manorax.api.errors import register_exception_handlers
from manorax.api.routers import artifacts, audit, auth, jobs, repairs, revisions, runs, system, verification, workflows
from manorax.api.security.bootstrap import BootstrapManager
from manorax.api.security.middleware import LocalSecurityMiddleware
from manorax.api.security.sessions import SessionManager
from manorax.api.services.execution_worker import ExecutionTask, ExecutionWorker, is_process_alive
from manorax.api.services.orchestrator import ApplicationOrchestrator
from manorax.api.services.repair_service import ApprovalVault
from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.store import ManoraxStore


def create_app(
    config: AppConfig | None = None,
    *,
    clock: Callable[[], float] | None = None,
    wall_clock: Callable[[], datetime] | None = None,
    bootstrap_sink: Callable[[str, int], None] | None = None,
    worker_runner: Callable[[ExecutionTask], RunResult] | None = None,
    runtime_policy: RuntimePolicy | None = None,
) -> FastAPI:
    """Create an isolated FastAPI application instance with owned SQLite, security, and worker lifespans."""
    if config is not None:
        cfg = config
    else:
        env_db = os.environ.get("MANORAX_DB_PATH", "").strip()
        env_art = os.environ.get("MANORAX_ARTIFACTS_DIR", "").strip()
        kwargs: dict[str, object] = {}
        if env_db:
            kwargs["db_path"] = Path(env_db)
        if env_art:
            kwargs["artifacts_dir"] = Path(env_art)
        cfg = AppConfig(**kwargs)  # type: ignore[arg-type]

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
        worker: ExecutionWorker | None = None
        approval_vault = ApprovalVault()
        try:
            schema_version = init_database(engine)
            store = ManoraxStore(engine)
            store.recover_interrupted_jobs_and_reservations(is_pid_alive=is_process_alive)

            worker = ExecutionWorker(
                store,
                cfg.artifacts_dir,
                execution_timeout_seconds=cfg.execution_timeout_seconds,
                max_queued_jobs=cfg.max_queued_jobs,
                custom_runner=worker_runner,
            )
            worker.start()
            orchestrator = ApplicationOrchestrator(
                store,
                worker,
                cfg.artifacts_dir,
                db_path=cfg.db_path,
                approval_vault=approval_vault,
                policy=runtime_policy,
            )

            app.state.config = cfg
            app.state.engine = engine
            app.state.store = store
            app.state.schema_version = schema_version
            app.state.bootstrap_manager = bootstrap_manager
            app.state.session_manager = session_manager
            app.state.approval_vault = approval_vault
            app.state.runtime_policy = runtime_policy
            app.state.worker = worker
            app.state.orchestrator = orchestrator
            bootstrap_manager.issue_startup_code(sink=bootstrap_sink)
            yield
        finally:
            if worker is not None:
                worker.shutdown()
            approval_vault.clear()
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
    app.include_router(runs.router, prefix=cfg.api_prefix)
    app.include_router(jobs.router, prefix=cfg.api_prefix)
    app.include_router(repairs.router, prefix=cfg.api_prefix)
    app.include_router(verification.router, prefix=cfg.api_prefix)
    app.include_router(revisions.router, prefix=cfg.api_prefix)
    app.include_router(audit.router, prefix=cfg.api_prefix)
    app.include_router(artifacts.router, prefix=cfg.api_prefix)
    register_exception_handlers(app)
    return app
