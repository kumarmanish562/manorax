"""Automated tests for BUILD-001 FastAPI foundation, lifespan, config, and health."""

from __future__ import annotations

import json
import socket
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest
import uvicorn
from pydantic import ValidationError

from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.database import SUPPORTED_SCHEMA_VERSION, create_sqlite_engine, init_database
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.repair import build_repaired_candidate_workflow
from manorax.schemas import Workflow
from manorax.store import ManoraxStore

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


@contextmanager
def _run_api_server(app: Any, port: int | None = None) -> Iterator[str]:
    bind_port = port or _free_port()
    config = uvicorn.Config(app, host="127.0.0.1", port=bind_port, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    base_url = f"http://127.0.0.1:{bind_port}"
    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"{base_url}/api/v1/health", timeout=1.0) as resp:
                if resp.status == 200:
                    break
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(0.05)
    else:
        server.should_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError(f"API server failed to start on {base_url}")

    try:
        yield base_url
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


def _http_get(url: str) -> tuple[int, dict[str, str], dict[str, Any]]:
    try:
        with urllib.request.urlopen(url, timeout=5.0) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, headers, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        headers = {k.lower(): v for k, v in exc.headers.items()}
        return exc.code, headers, json.loads(exc.read().decode("utf-8"))


def test_app_config_defaults_and_invalid_rejection(tmp_path: Path) -> None:
    cfg = AppConfig()
    assert cfg.host == "127.0.0.1"
    assert cfg.port == 8000
    assert cfg.api_prefix == "/api/v1"

    with pytest.raises(ValidationError):
        AppConfig(host="0.0.0.0", db_path=tmp_path / "a.db")
    with pytest.raises(ValidationError):
        AppConfig(host="192.168.1.10", db_path=tmp_path / "a.db")
    with pytest.raises(ValidationError):
        AppConfig(port=0, db_path=tmp_path / "a.db")
    with pytest.raises(ValidationError):
        AppConfig(db_path=Path("../escape.db"))


def test_health_endpoint_headers_and_existing_db_preservation(tmp_path: Path) -> None:
    db_path = tmp_path / "preserved.db"
    wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)

    # Pre-populate DB before app startup
    pre_engine = create_sqlite_engine(db_path)
    init_database(pre_engine)
    pre_store = ManoraxStore(pre_engine)
    pre_store.save_initial_workflow(wf)
    pre_engine.dispose()

    cfg = AppConfig(db_path=db_path)
    app = create_app(cfg)
    with _run_api_server(app) as base_url:
        status, headers, body = _http_get(f"{base_url}/api/v1/health")
        assert status == 200
        assert body == {"status": "ok", "schema_version": SUPPORTED_SCHEMA_VERSION}
        assert "no-store" in headers.get("cache-control", "")
        assert headers.get("x-content-type-options") == "nosniff"
        assert str(db_path) not in json.dumps(body)

    # Repeated startup preserves existing data
    app2 = create_app(cfg)
    with _run_api_server(app2) as base_url2:
        status2, _, body2 = _http_get(f"{base_url2}/api/v1/health")
        assert status2 == 200
        assert body2["schema_version"] == SUPPORTED_SCHEMA_VERSION
        assert app2.state.store.get_active_revision(wf.workflow_id).revision_id == "w01-report-download:v1"


def test_unknown_routes_disabled_docs_and_absence_of_sensitive_endpoints(tmp_path: Path) -> None:
    app = create_app(AppConfig(db_path=tmp_path / "routes.db"))
    with _run_api_server(app) as base_url:
        for path in ("/docs", "/redoc", "/openapi.json", "/api/v1/workflows", "/api/v1/runs", "/api/v1/audit"):
            status, _, body = _http_get(f"{base_url}{path}")
            assert status == 404
            assert body["error_code"] == "NOT_FOUND"
            assert "request_id" in body


def test_sanitized_internal_error_response(tmp_path: Path) -> None:
    app = create_app(AppConfig(db_path=tmp_path / "err.db"))

    @app.get("/api/v1/_test-boom")
    def _boom() -> dict[str, str]:
        raise RuntimeError("SECRET_INTERNAL_PATH_C:\\Users\\secret")

    with _run_api_server(app) as base_url:
        status, headers, body = _http_get(f"{base_url}/api/v1/_test-boom")
        assert status == 500
        assert body["error_code"] == "INTERNAL_ERROR"
        assert body["message"] == "An internal error occurred."
        assert "SECRET_INTERNAL_PATH" not in json.dumps(body)
        assert "no-store" in headers.get("cache-control", "")


def test_instance_isolation_and_approval_requirement_preserved(tmp_path: Path) -> None:
    app_a = create_app(AppConfig(db_path=tmp_path / "a.db"))
    app_b = create_app(AppConfig(db_path=tmp_path / "b.db"))
    with _run_api_server(app_a), _run_api_server(app_b):
        assert app_a.state.store is not app_b.state.store
        assert app_a.state.engine is not app_b.state.engine

    # Existing APPROVAL_REQUIRED enforcement remains intact
    wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
    cand = build_repaired_candidate_workflow(wf, "#download-report")
    res = execute_workflow(cand, RuntimePolicy(), tmp_path / "unauth")
    assert res.status == "BLOCKED"
    assert res.failure_code == "APPROVAL_REQUIRED"
