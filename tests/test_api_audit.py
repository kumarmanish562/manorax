"""Automated API tests for append-only audit history, pagination, filtering, and redaction."""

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

import uvicorn

from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.store import _append_audit

RECORDER_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "recorder-session-v1.json"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


@contextmanager
def _run_api_server(app: Any) -> Iterator[str]:
    bind_port = _free_port()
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


def _http_req(url: str, *, method: str = "GET", headers: dict[str, str] | None = None, json_body: dict[str, Any] | None = None) -> tuple[int, dict[str, Any] | None]:
    data = json.dumps(json_body).encode("utf-8") if json_body is not None else None
    req_h = dict(headers or {})
    if json_body is not None:
        req_h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            raw = resp.read()
            return resp.status, json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        return exc.code, json.loads(raw.decode("utf-8")) if raw else None


def test_audit_api_auth_filtering_pagination_and_redaction(tmp_path: Path) -> None:
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=tmp_path / "audit.db"),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    rec = json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))

    with _run_api_server(app) as base_url:
        s_u, _ = _http_req(f"{base_url}/api/v1/audit")
        assert s_u == 401

        _, boot = _http_req(f"{base_url}/api/v1/auth/bootstrap", method="POST", json_body={"bootstrap_code": codes[0]})
        assert boot is not None
        token, csrf = boot["session_token"], boot["csrf_token"]
        auth_h = {"X-Manorax-Token": token}
        mut_h = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        # Untrusted Origin rejected
        s_orig, _ = _http_req(f"{base_url}/api/v1/audit", headers={"X-Manorax-Token": token, "Origin": "http://evil.com"})
        assert s_orig == 403

        _http_req(f"{base_url}/api/v1/workflows/import", method="POST", headers=mut_h, json_body={"session": rec})

        # Inject a synthetic audit event with a sensitive key to verify redaction
        with app.state.store.session_factory() as db_sess:
            _append_audit(
                db_sess,
                "TEST_REDACTION",
                workflow_id="w01-report-download",
                detail={"nonce": "SECRET_NONCE_123", "safe": "ok"},
            )
            db_sess.commit()

        s_a, aud_b = _http_req(f"{base_url}/api/v1/audit?limit=1&offset=0", headers=auth_h)
        assert s_a == 200 and aud_b is not None
        assert aud_b["total"] == 2 and len(aud_b["items"]) == 1

        s_f, filt_b = _http_req(f"{base_url}/api/v1/audit?event_type=TEST_REDACTION", headers=auth_h)
        assert s_f == 200 and filt_b is not None and filt_b["total"] == 1
        assert "SECRET_NONCE_123" not in json.dumps(filt_b)
        assert filt_b["items"][0]["detail"]["nonce"] == "[REDACTED]"
