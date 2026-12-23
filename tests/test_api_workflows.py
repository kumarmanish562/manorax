"""Automated tests for BUILD-003 workflow import, listing, detail, and revision APIs."""

from __future__ import annotations

import copy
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

from manorax.api.app import create_app
from manorax.api.config import AppConfig
from manorax.database import SUPPORTED_SCHEMA_VERSION, create_sqlite_engine
from manorax.db_models import SchemaMetaModel, WorkflowModel, WorkflowRevisionModel
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.generator import compute_workflow_hash, generate_workflow
from manorax.repair import build_repaired_candidate_workflow
from manorax.schemas import Workflow

RECORDER_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "recorder-session-v1.json"
WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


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


def _http_request(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    raw_body: bytes | None = None,
    json_body: dict[str, Any] | None = None,
) -> tuple[int, dict[str, str], dict[str, Any] | None]:
    data = raw_body if raw_body is not None else (json.dumps(json_body).encode("utf-8") if json_body is not None else None)
    req_headers = dict(headers or {})
    if json_body is not None and "Content-Type" not in req_headers:
        req_headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            raw = resp.read()
            return resp.status, resp_headers, json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        resp_headers = {k.lower(): v for k, v in exc.headers.items()}
        raw = exc.read()
        return exc.code, resp_headers, json.loads(raw.decode("utf-8")) if raw else None


def _bootstrap_session(base_url: str, code: str) -> tuple[str, str]:
    status, _, body = _http_request(
        f"{base_url}/api/v1/auth/bootstrap",
        method="POST",
        json_body={"bootstrap_code": code},
    )
    assert status == 200 and body is not None
    return body["session_token"], body["csrf_token"]


def _load_recording_fixture() -> dict[str, Any]:
    return json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))


def test_workflow_import_list_detail_revisions_and_restart_persistence(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # 39. Ensure no browser execution occurs during import
    def _no_playwright(*_args: Any, **_kwargs: Any) -> Any:
        raise AssertionError("Playwright must not be invoked during workflow import")

    monkeypatch.setattr("manorax.executor.execute_workflow", _no_playwright)

    db_path = tmp_path / "workflows.db"
    codes_1: list[str] = []
    app_1 = create_app(
        AppConfig(db_path=db_path),
        bootstrap_sink=lambda c, _ttl: codes_1.append(c),
    )
    recording = _load_recording_fixture()
    expected_wf = generate_workflow(recording, input_classification="recorder_export")
    expected_hash = compute_workflow_hash(expected_wf)

    with _run_api_server(app_1) as base_url:
        token, csrf = _bootstrap_session(base_url, codes_1[0])
        auth_headers = {"X-Manorax-Token": token}
        mut_headers = {"X-Manorax-Token": token, "X-CSRF-Token": csrf}

        # 7. Empty workflow list
        s, h, body = _http_request(f"{base_url}/api/v1/workflows", headers=auth_headers)
        assert s == 200 and body == {"items": [], "total": 0, "limit": 50, "offset": 0}
        assert "no-store" in h.get("cache-control", "")

        # 1-5. Import valid recording, deterministic generation, schema validation, persistence
        s, h, imp_body = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": recording},
        )
        assert s == 201 and imp_body is not None
        assert imp_body["workflow_id"] == "w01-report-download"
        assert imp_body["active_revision_id"] == "w01-report-download:v1"
        assert imp_body["active_version"] == 1
        assert imp_body["active_lifecycle_status"] == "ACTIVE"
        assert imp_body["active_workflow_hash"] == expected_hash
        assert len(imp_body["steps"]) == 4
        assert "no-store" in h.get("cache-control", "")

        # 34. Duplicate import with identical content is idempotent (200) and preserves data
        s_dup, _, dup_body = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": recording},
        )
        assert s_dup == 200 and dup_body is not None
        assert dup_body["active_workflow_hash"] == expected_hash

        # 34. Duplicate import with conflicting session_id returns 409 and preserves original
        conflicting = copy.deepcopy(recording)
        conflicting["session_id"] = "w01-other-session-999"
        s_conf, _, conf_body = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": conflicting},
        )
        assert s_conf == 409 and conf_body is not None and conf_body["error_code"] == "CONFLICT"

        # 6, 8, 9, 10, 11. List, detail, revision list, revision detail, pagination
        s_list, _, list_body = _http_request(f"{base_url}/api/v1/workflows?limit=10&offset=0", headers=auth_headers)
        assert s_list == 200 and list_body is not None
        assert list_body["total"] == 1
        assert list_body["items"][0]["workflow_id"] == "w01-report-download"

        s_page2, _, page2_body = _http_request(f"{base_url}/api/v1/workflows?limit=10&offset=1", headers=auth_headers)
        assert s_page2 == 200 and page2_body is not None and page2_body["items"] == []

        s_det, _, det_body = _http_request(f"{base_url}/api/v1/workflows/w01-report-download", headers=auth_headers)
        assert s_det == 200 and det_body is not None
        assert det_body["source_session_id"] == recording["session_id"]

        s_revs, _, revs_body = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/revisions?limit=10&offset=0",
            headers=auth_headers,
        )
        assert s_revs == 200 and revs_body is not None
        assert revs_body["total"] == 1
        assert revs_body["items"][0]["revision_id"] == "w01-report-download:v1"

        s_rdet, _, rdet_body = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/revisions/w01-report-download:v1",
            headers=auth_headers,
        )
        assert s_rdet == 200 and rdet_body is not None
        assert rdet_body["workflow_hash"] == expected_hash
        assert rdet_body["lifecycle_status"] == "ACTIVE"

    # 12 & 37. Persistence across restart and schema version remains 0.1.0
    engine_check = create_sqlite_engine(db_path)
    from sqlalchemy.orm import Session

    with Session(engine_check) as check_sess:
        meta = check_sess.get(SchemaMetaModel, "schema_version")
        assert meta is not None and meta.value == SUPPORTED_SCHEMA_VERSION == "0.1.0"
    engine_check.dispose()

    codes_2: list[str] = []
    app_2 = create_app(
        AppConfig(db_path=db_path),
        bootstrap_sink=lambda c, _ttl: codes_2.append(c),
    )
    with _run_api_server(app_2) as base_url_2:
        token_2, _ = _bootstrap_session(base_url_2, codes_2[0])
        s_after, _, body_after = _http_request(
            f"{base_url_2}/api/v1/workflows/w01-report-download",
            headers={"X-Manorax-Token": token_2},
        )
        assert s_after == 200 and body_after is not None
        assert body_after["active_workflow_hash"] == expected_hash


def test_workflow_input_validation_and_no_partial_persistence(tmp_path: Path) -> None:
    db_path = tmp_path / "validation.db"
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=db_path, max_request_body_bytes=4096),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    base_rec = _load_recording_fixture()

    with _run_api_server(app) as base_url:
        token, csrf = _bootstrap_session(base_url, codes[0])
        mut_headers = {"X-Manorax-Token": token, "X-CSRF-Token": csrf, "Content-Type": "application/json"}

        # 13. Malformed JSON
        s, _, body = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            raw_body=b"{not-valid-json",
        )
        assert s == 422 and body is not None and body["error_code"] == "VALIDATION_ERROR"

        # 14. Missing required recording fields
        missing = copy.deepcopy(base_rec)
        del missing["events"]
        s, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": missing},
        )
        assert s == 422

        # 15. Unsupported schema version
        bad_ver = copy.deepcopy(base_rec)
        bad_ver["schema_version"] = "9.9.9"
        s, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": bad_ver},
        )
        assert s == 422

        # 16. Unsupported action type
        bad_act = copy.deepcopy(base_rec)
        bad_act["events"][3]["event_type"] = "eval_js"
        s, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": bad_act},
        )
        assert s == 422

        # 17. Oversized request
        huge = copy.deepcopy(base_rec)
        huge["extra_blob"] = "x" * 6000
        s_413, _, body_413 = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": huge},
        )
        assert s_413 == 413 and body_413 is not None and body_413["error_code"] == "PAYLOAD_TOO_LARGE"

        # 20 & 38. Unexpected trusted authorization metadata rejected
        tampered_wrapper = {"session": base_rec, "promoted": True, "verified": True}
        s, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body=tampered_wrapper,
        )
        assert s == 422

        tampered_sess = copy.deepcopy(base_rec)
        tampered_sess["authorized"] = True
        s, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers=mut_headers,
            json_body={"session": tampered_sess},
        )
        assert s == 422

        # 18 & 19. Invalid workflow / revision identifiers
        s_bad_wf, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/bad$id",
            headers={"X-Manorax-Token": token},
        )
        assert s_bad_wf == 422

        s_bad_rev, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/revisions/bad$rev",
            headers={"X-Manorax-Token": token},
        )
        assert s_bad_rev == 422

        # 35. Failed imports created zero partial records
        s_empty, _, empty_body = _http_request(
            f"{base_url}/api/v1/workflows",
            headers={"X-Manorax-Token": token},
        )
        assert s_empty == 200 and empty_body is not None and empty_body["total"] == 0


def test_workflow_security_cross_workflow_and_approval_boundary(tmp_path: Path) -> None:
    db_path = tmp_path / "sec_wf.db"
    codes: list[str] = []
    app = create_app(
        AppConfig(db_path=db_path),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )
    recording = _load_recording_fixture()

    with _run_api_server(app) as base_url:
        # 22-26. Unauthenticated requests rejected
        for method, path in (
            ("POST", "/api/v1/workflows/import"),
            ("GET", "/api/v1/workflows"),
            ("GET", "/api/v1/workflows/w01-report-download"),
            ("GET", "/api/v1/workflows/w01-report-download/revisions"),
            ("GET", "/api/v1/workflows/w01-report-download/revisions/w01-report-download:v1"),
        ):
            s, _, _ = _http_request(
                f"{base_url}{path}",
                method=method,
                json_body={"session": recording} if method == "POST" else None,
            )
            assert s == 401

        token, csrf = _bootstrap_session(base_url, codes[0])
        _, other_csrf, _ = app.state.session_manager.create_session()

        # 27-29. Missing, incorrect, and cross-session CSRF rejected
        for bad_headers in (
            {"X-Manorax-Token": token},
            {"X-Manorax-Token": token, "X-CSRF-Token": "wrong-csrf"},
            {"X-Manorax-Token": token, "X-CSRF-Token": other_csrf},
        ):
            s, _, _ = _http_request(
                f"{base_url}/api/v1/workflows/import",
                method="POST",
                headers=bad_headers,
                json_body={"session": recording},
            )
            assert s == 403

        # 31. Untrusted Origin rejected
        s_orig, _, _ = _http_request(
            f"{base_url}/api/v1/workflows",
            headers={"X-Manorax-Token": token, "Origin": "http://evil.com"},
        )
        assert s_orig == 403

        # Import valid workflow
        s_imp, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers={"X-Manorax-Token": token, "X-CSRF-Token": csrf},
            json_body={"session": recording},
        )
        assert s_imp == 201

        # 32. Cross-workflow revision reference rejected (404)
        with app.state.store.session_factory() as db_sess:
            db_sess.add(
                WorkflowModel(
                    workflow_id="other-wf",
                    name="Other Workflow",
                    active_revision_id=None,
                    created_at="2026-12-23T00:00:00Z",
                )
            )
            db_sess.add(
                WorkflowRevisionModel(
                    revision_id="other-wf:v1",
                    workflow_id="other-wf",
                    version=1,
                    workflow_hash="0" * 64,
                    parent_revision_id=None,
                    repair_proposal_id=None,
                    lifecycle_status="ACTIVE",
                    workflow_json="{}",
                    created_at="2026-12-23T00:00:00Z",
                )
            )
            db_sess.commit()

        s_cross, _, _ = _http_request(
            f"{base_url}/api/v1/workflows/w01-report-download/revisions/other-wf:v1",
            headers={"X-Manorax-Token": token},
        )
        assert s_cross == 404

        # 33. No sensitive error response leakage on validation error
        s_err, _, err_body = _http_request(
            f"{base_url}/api/v1/workflows/import",
            method="POST",
            headers={"X-Manorax-Token": token, "X-CSRF-Token": csrf},
            json_body={"session": {"secret_field": "TOP_SECRET_VALUE"}},
        )
        assert s_err == 422 and err_body is not None
        assert "TOP_SECRET_VALUE" not in json.dumps(err_body)
        assert token not in json.dumps(err_body)

    # 40. Existing APPROVAL_REQUIRED enforcement unchanged
    wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
    cand = build_repaired_candidate_workflow(wf, "#download-report")
    res = execute_workflow(cand, RuntimePolicy(), tmp_path / "unauth")
    assert res.status == "BLOCKED"
    assert res.failure_code == "APPROVAL_REQUIRED"
