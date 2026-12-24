"""Automated security tests for BUILD-002 local owner bootstrap, sessions, CSRF, Host, Origin, and CORS."""

from __future__ import annotations

import json
import logging
import socket
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pytest
import uvicorn
from fastapi import Depends

from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.api.security.dependencies import (
    AuthenticatedSession,
    require_authenticated_csrf,
    require_authenticated_session,
)
from manorax.api.security.sessions import SessionLimitError
from manorax.database import SUPPORTED_SCHEMA_VERSION
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.repair import build_repaired_candidate_workflow
from manorax.schemas import Workflow

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


class _FakeClock:
    def __init__(self, initial: float = 1000.0) -> None:
        self.now = initial

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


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


def _http_request(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    json_body: dict[str, Any] | None = None,
) -> tuple[int, dict[str, str], list[str], dict[str, Any] | None]:
    data = json.dumps(json_body).encode("utf-8") if json_body is not None else None
    req_headers = dict(headers or {})
    if json_body is not None:
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            set_cookies = resp.headers.get_all("Set-Cookie") or []
            raw = resp.read()
            parsed = json.loads(raw.decode("utf-8")) if raw else None
            return resp.status, resp_headers, set_cookies, parsed
    except urllib.error.HTTPError as exc:
        resp_headers = {k.lower(): v for k, v in exc.headers.items()}
        set_cookies = exc.headers.get_all("Set-Cookie") or []
        raw = exc.read()
        parsed = json.loads(raw.decode("utf-8")) if raw else None
        return exc.code, resp_headers, set_cookies, parsed


def _raw_socket_http(host: str, port: int, raw_request: bytes) -> tuple[int, str]:
    with socket.create_connection((host, port), timeout=5.0) as sock:
        sock.sendall(raw_request)
        chunks: list[bytes] = []
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            chunks.append(chunk)
    text = b"".join(chunks).decode("utf-8", errors="replace")
    status_line = text.splitlines()[0]
    status_code = int(status_line.split()[1])
    return status_code, text


def _attach_test_protected_routes(app: Any) -> None:
    @app.get("/api/v1/_test/protected-get")
    def _protected_get(session: AuthenticatedSession = Depends(require_authenticated_session)) -> dict[str, Any]:
        return {"ok": True, "expires_at": session.expires_at_utc.isoformat()}

    @app.post("/api/v1/_test/protected-post")
    def _protected_post(session: AuthenticatedSession = Depends(require_authenticated_csrf)) -> dict[str, Any]:
        return {"mutated": True, "expires_at": session.expires_at_utc.isoformat()}


def test_bootstrap_lifecycle_replay_expiry_and_attempt_limits(tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.DEBUG)
    clock = _FakeClock()
    captured_codes: list[str] = []

    app = create_app(
        AppConfig(db_path=tmp_path / "sec1.db", bootstrap_ttl_seconds=60, bootstrap_max_attempts=3),
        clock=clock,
        bootstrap_sink=lambda code, _ttl: captured_codes.append(code),
    )

    with _run_api_server(app) as base_url:
        assert len(captured_codes) == 1
        code = captured_codes[0]

        # 2. Missing bootstrap credential
        s, _, _, body = _http_request(f"{base_url}/api/v1/auth/bootstrap", method="POST", json_body={})
        assert s == 422
        assert body is not None and body["error_code"] == "VALIDATION_ERROR"

        # 3. Invalid bootstrap credential
        s, _, _, body = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": "wrong-code"},
        )
        assert s == 401
        assert body is not None and body["error_code"] == "AUTHORIZATION_FAILED"
        assert "wrong-code" not in json.dumps(body)

        # 1. Valid owner bootstrap
        s, headers, set_cookies, body = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": code},
        )
        assert s == 200
        assert "no-store" in headers.get("cache-control", "")
        assert body is not None
        session_token = body["session_token"]
        csrf_token = body["csrf_token"]
        assert session_token and csrf_token

        # 23. Session cookie attributes
        assert len(set_cookies) == 1
        cookie_hdr = set_cookies[0]
        assert "httponly" in cookie_hdr.lower()
        assert "samesite=strict" in cookie_hdr.lower()
        assert "path=/api/v1" in cookie_hdr.lower()
        assert "domain=" not in cookie_hdr.lower()

        # 5. Bootstrap replay rejection
        s, _, _, _ = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": code},
        )
        assert s == 401

        # 24. No credentials in logs
        log_text = caplog.text
        assert code not in log_text
        assert session_token not in log_text
        assert csrf_token not in log_text

    # 4. Expired bootstrap credential
    captured_exp: list[str] = []
    exp_clock = _FakeClock()
    app_exp = create_app(
        AppConfig(db_path=tmp_path / "sec_exp.db", bootstrap_ttl_seconds=10),
        clock=exp_clock,
        bootstrap_sink=lambda c, _ttl: captured_exp.append(c),
    )
    with _run_api_server(app_exp) as base_url:
        exp_clock.advance(11.0)
        s, _, _, _ = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": captured_exp[0]},
        )
        assert s == 401

    # 28. Bootstrap attempt limits
    captured_lock: list[str] = []
    app_lock = create_app(
        AppConfig(db_path=tmp_path / "sec_lock.db", bootstrap_max_attempts=2),
        bootstrap_sink=lambda c, _ttl: captured_lock.append(c),
    )
    with _run_api_server(app_lock) as base_url:
        for _ in range(2):
            s, _, _, _ = _http_request(
                f"{base_url}/api/v1/auth/bootstrap",
                method="POST",
                json_body={"bootstrap_code": "bad"},
            )
            assert s == 401
        s_locked, _, _, body_locked = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": captured_lock[0]},
        )
        assert s_locked == 429
        assert body_locked is not None and body_locked["error_code"] == "RATE_LIMITED"


def test_concurrent_bootstrap_redemption_allows_only_one(tmp_path: Path) -> None:
    captured: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "conc.db"),
        bootstrap_sink=lambda c, _ttl: captured.append(c),
    )
    with _run_api_server(app) as base_url:
        code = captured[0]
        barrier = threading.Barrier(8)

        def _redeem() -> int:
            barrier.wait(timeout=5.0)
            s, _, _, _ = _http_request(
                f"{base_url}/api/v1/auth/bootstrap",
                method="POST",
                json_body={"bootstrap_code": code},
            )
            return s

        with ThreadPoolExecutor(max_workers=8) as pool:
            statuses = list(pool.map(lambda _: _redeem(), range(8)))

        assert statuses.count(200) == 1
        assert statuses.count(401) == 7


def test_session_auth_csrf_expiry_revocation_and_logout(tmp_path: Path) -> None:
    clock = _FakeClock()
    captured: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "sess.db", session_ttl_seconds=60),
        clock=clock,
        wall_clock=lambda: datetime.now(timezone.utc),
        bootstrap_sink=lambda c, _ttl: captured.append(c),
    )
    _attach_test_protected_routes(app)

    with _run_api_server(app) as base_url:
        # 7. Unauthorized protected GET
        s, _, _, _ = _http_request(f"{base_url}/api/v1/auth/session")
        assert s == 401
        s2, _, _, _ = _http_request(f"{base_url}/api/v1/_test/protected-get")
        assert s2 == 401

        # Bootstrap session A
        s, _, _, body_a = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": captured[0]},
        )
        assert s == 200 and body_a is not None
        token_a = body_a["session_token"]
        csrf_a = body_a["csrf_token"]

        # 8. Authorized protected GET (no raw session_token exposed in /auth/session; supports CSRF recovery)
        s, headers, _, sess_body = _http_request(
            f"{base_url}/api/v1/auth/session",
            headers={"X-Manorax-Token": token_a},
        )
        assert s == 200 and sess_body is not None
        assert sess_body["authenticated"] is True
        assert sess_body["csrf_token"] == csrf_a
        assert token_a not in json.dumps(sess_body)
        assert "no-store" in headers.get("cache-control", "")

        # Conflicting header + cookie rejected
        s_conflict, _, _, _ = _http_request(
            f"{base_url}/api/v1/auth/session",
            headers={"X-Manorax-Token": token_a, "Cookie": "manorax_session=other-token"},
        )
        assert s_conflict == 401

        # Oversized Content-Length rejected with 413
        port = int(base_url.rsplit(":", 1)[1])
        s_413, raw_413 = _raw_socket_http(
            "127.0.0.1",
            port,
            (
                f"POST /api/v1/auth/bootstrap HTTP/1.1\r\n"
                f"Host: 127.0.0.1:{port}\r\n"
                f"Content-Type: application/json\r\n"
                f"Content-Length: 9999999\r\n"
                f"Connection: close\r\n\r\n"
                f'{{"bootstrap_code":"x"}}'
            ).encode("ascii"),
        )
        assert s_413 == 413 and "PAYLOAD_TOO_LARGE" in raw_413

        # Cookie-based GET also works
        s_cookie, _, _, _ = _http_request(
            f"{base_url}/api/v1/_test/protected-get",
            headers={"Cookie": f"manorax_session={token_a}"},
        )
        assert s_cookie == 200

        # 12. Missing CSRF token rejection
        s_no_csrf, _, _, _ = _http_request(
            f"{base_url}/api/v1/_test/protected-post",
            method="POST",
            headers={"X-Manorax-Token": token_a},
        )
        assert s_no_csrf == 403

        # 13. Incorrect CSRF token rejection
        s_bad_csrf, _, _, _ = _http_request(
            f"{base_url}/api/v1/_test/protected-post",
            method="POST",
            headers={"X-Manorax-Token": token_a, "X-CSRF-Token": "wrong-csrf"},
        )
        assert s_bad_csrf == 403

        # 14. Cross-session CSRF rejection
        token_b, csrf_b, _ = app.state.session_manager.create_session()
        s_cross, _, _, _ = _http_request(
            f"{base_url}/api/v1/_test/protected-post",
            method="POST",
            headers={"X-Manorax-Token": token_a, "X-CSRF-Token": csrf_b},
        )
        assert s_cross == 403

        # 15. Valid authenticated state-changing request
        s_ok, _, _, post_body = _http_request(
            f"{base_url}/api/v1/_test/protected-post",
            method="POST",
            headers={"X-Manorax-Token": token_a, "X-CSRF-Token": csrf_a},
        )
        assert s_ok == 200 and post_body is not None and post_body["mutated"] is True

        # 11. Logout invalidation (requires CSRF)
        s_logout_no_csrf, _, _, _ = _http_request(
            f"{base_url}/api/v1/auth/logout",
            method="POST",
            headers={"X-Manorax-Token": token_a},
        )
        assert s_logout_no_csrf == 403

        s_logout, _, logout_cookies, logout_body = _http_request(
            f"{base_url}/api/v1/auth/logout",
            method="POST",
            headers={"X-Manorax-Token": token_a, "X-CSRF-Token": csrf_a},
        )
        assert s_logout == 200 and logout_body == {"status": "invalidated"}
        assert any("max-age=0" in c.lower() for c in logout_cookies)

        # 10. Revoked session rejection
        s_after_logout, _, _, _ = _http_request(
            f"{base_url}/api/v1/auth/session",
            headers={"X-Manorax-Token": token_a},
        )
        assert s_after_logout == 401

        # 9. Expired session rejection
        clock.advance(61.0)
        s_expired, _, _, _ = _http_request(
            f"{base_url}/api/v1/auth/session",
            headers={"X-Manorax-Token": token_b},
        )
        assert s_expired == 401


def test_host_origin_cors_and_sec_fetch_controls(tmp_path: Path) -> None:
    captured: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "cors.db"),
        bootstrap_sink=lambda c, _ttl: captured.append(c),
    )
    with _run_api_server(app) as base_url:
        port = int(base_url.rsplit(":", 1)[1])

        # 16. Untrusted Host rejection & X-Forwarded-Host bypass rejection
        s_evil_host, text_evil = _raw_socket_http(
            "127.0.0.1",
            port,
            (
                f"GET /api/v1/health HTTP/1.1\r\n"
                f"Host: evil.com:{port}\r\n"
                f"X-Forwarded-Host: 127.0.0.1:{port}\r\n"
                f"Connection: close\r\n\r\n"
            ).encode("ascii"),
        )
        assert s_evil_host == 403
        assert "AUTHORIZATION_FAILED" in text_evil

        s_wrong_port, _ = _raw_socket_http(
            "127.0.0.1",
            port,
            f"GET /api/v1/health HTTP/1.1\r\nHost: 127.0.0.1:9999\r\nConnection: close\r\n\r\n".encode("ascii"),
        )
        assert s_wrong_port == 403

        # 17. Malformed Host rejection
        s_bad_host, _ = _raw_socket_http(
            "127.0.0.1",
            port,
            f"GET /api/v1/health HTTP/1.1\r\nHost: user@127.0.0.1:{port}\r\nConnection: close\r\n\r\n".encode("ascii"),
        )
        assert s_bad_host == 403

        # 18. Untrusted Origin rejection
        for bad_origin in ("http://evil.com", "http://127.0.0.1.evil.com", "https://127.0.0.1:8000"):
            s_orig, _, _, _ = _http_request(
                f"{base_url}/api/v1/health",
                headers={"Origin": bad_origin},
            )
            assert s_orig == 403

        # 19. Null Origin rejection
        s_null, _, _, _ = _http_request(f"{base_url}/api/v1/health", headers={"Origin": "null"})
        assert s_null == 403

        # 20. Missing Origin behavior: Sec-Fetch-Site: cross-site rejected; missing Origin still requires auth
        s_cross_site, _, _, _ = _http_request(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            headers={"Sec-Fetch-Site": "cross-site"},
            json_body={"bootstrap_code": captured[0]},
        )
        assert s_cross_site == 403

        s_missing_origin_unauth, _, _, _ = _http_request(f"{base_url}/api/v1/auth/session")
        assert s_missing_origin_unauth == 401

        # 21. Unauthorized CORS preflight
        s_pre_bad, pre_bad_headers, _, _ = _http_request(
            f"{base_url}/api/v1/auth/session",
            method="OPTIONS",
            headers={"Origin": "http://evil.com", "Access-Control-Request-Method": "GET"},
        )
        assert s_pre_bad == 403
        assert "access-control-allow-origin" not in pre_bad_headers

        # 22. Authorized CORS preflight
        s_pre_ok, pre_ok_headers, _, _ = _http_request(
            f"{base_url}/api/v1/auth/session",
            method="OPTIONS",
            headers={"Origin": "http://127.0.0.1:5173", "Access-Control-Request-Method": "POST"},
        )
        assert s_pre_ok == 204
        assert pre_ok_headers.get("access-control-allow-origin") == "http://127.0.0.1:5173"
        assert pre_ok_headers.get("access-control-allow-credentials") == "false"
        assert pre_ok_headers.get("vary") == "Origin"


def test_restart_isolation_bounded_sessions_health_and_safety_preserved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    db_path = tmp_path / "restart.db"
    codes_1: list[str] = []
    app_1 = create_app(
        AppConfig(db_path=db_path, max_sessions=2),
        bootstrap_sink=lambda c, _ttl: codes_1.append(c),
    )
    with _run_api_server(app_1) as base_url_1:
        s, _, _, body = _http_request(
            f"{base_url_1}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": codes_1[0]},
        )
        assert s == 200 and body is not None
        token_1 = body["session_token"]

        # 27. Bounded session storage
        app_1.state.session_manager.create_session()
        with pytest.raises(SessionLimitError):
            app_1.state.session_manager.create_session()

        # 26. Application instance isolation
        app_other = create_app(AppConfig(db_path=tmp_path / "other.db"))
        with _run_api_server(app_other) as base_other:
            s_iso, _, _, _ = _http_request(
                f"{base_other}/api/v1/auth/session",
                headers={"X-Manorax-Token": token_1},
            )
            assert s_iso == 401

        # 29. Minimal public health response & 32. No premature sensitive routes
        s_h, _, _, body_h = _http_request(f"{base_url_1}/api/v1/health")
        assert s_h == 200 and body_h == {"status": "ok", "schema_version": SUPPORTED_SCHEMA_VERSION}
        for route in ("/api/v1/repairs", "/api/v1/dashboard"):
            s_404, _, _, _ = _http_request(f"{base_url_1}{route}", headers={"X-Manorax-Token": token_1})
            assert s_404 == 404

    # 25. Restart invalidation
    app_2 = create_app(AppConfig(db_path=db_path))
    with _run_api_server(app_2) as base_url_2:
        s_restart, _, _, _ = _http_request(
            f"{base_url_2}/api/v1/auth/session",
            headers={"X-Manorax-Token": token_1},
        )
        assert s_restart == 401

    # 30. Existing APPROVAL_REQUIRED enforcement unchanged
    wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
    cand = build_repaired_candidate_workflow(wf, "#download-report")
    res = execute_workflow(cand, RuntimePolicy(), tmp_path / "unauth")
    assert res.status == "BLOCKED"
    assert res.failure_code == "APPROVAL_REQUIRED"

    # 31. Startup failure cleanup disposes engine
    disposed = {"called": False}

    class _FakeEngine:
        def dispose(self) -> None:
            disposed["called"] = True

    monkeypatch.setattr("manorax.api.app.create_sqlite_engine", lambda *a, **kw: _FakeEngine())

    def _boom(_engine: Any) -> str:
        raise RuntimeError("init failed")

    import asyncio

    monkeypatch.setattr("manorax.api.app.init_database", _boom)
    app_fail = create_app(AppConfig(db_path=tmp_path / "fail.db"))

    async def _enter_lifespan() -> None:
        async with app_fail.router.lifespan_context(app_fail):
            pass

    with pytest.raises(RuntimeError, match="init failed"):
        asyncio.run(_enter_lifespan())
    assert disposed["called"] is True
