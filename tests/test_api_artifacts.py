"""Automated API tests for artifact metadata and COR-003-04 secure download routes."""

from __future__ import annotations

import hashlib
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
from manorax.execution_schemas import ArtifactRef, RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.schemas import Workflow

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


def _http_raw(url: str, *, headers: dict[str, str] | None = None, method: str = "GET", json_body: dict[str, Any] | None = None) -> tuple[int, dict[str, str], bytes]:
    data = json.dumps(json_body).encode("utf-8") if json_body is not None else None
    req_h = dict(headers or {})
    if json_body is not None:
        req_h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            return resp.status, {k.lower(): v for k, v in resp.headers.items()}, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, {k.lower(): v for k, v in exc.headers.items()}, exc.read()


def test_artifact_metadata_download_and_tampering_rejection(tmp_path: Path) -> None:
    codes: list[str] = []
    art_root = tmp_path / "artifacts"
    app = create_app(
        AppConfig(db_path=tmp_path / "art.db", artifacts_dir=art_root),
        bootstrap_sink=lambda c, _ttl: codes.append(c),
    )

    with _run_api_server(app) as base_url:
        _, _, boot_raw = _http_raw(
            f"{base_url}/api/v1/auth/bootstrap",
            method="POST",
            json_body={"bootstrap_code": codes[0]},
        )
        token = json.loads(boot_raw.decode("utf-8"))["session_token"]
        auth_h = {"X-Manorax-Token": token}

        wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
        app.state.store.save_initial_workflow(wf)
        run_dir = art_root / "run-art-1"
        run_dir.mkdir(parents=True)
        csv_bytes = b"report_id,period,category,region,amount\nRPT-001,2026-11,sales,North,12500\n"
        (run_dir / "sales-2026-11.csv").write_bytes(csv_bytes)
        sha = hashlib.sha256(csv_bytes).hexdigest()

        run_res = RunResult(
            run_id="run-art-1",
            workflow_id=wf.workflow_id,
            workflow_version=1,
            workflow_hash=compute_workflow_hash(wf),
            policy_id="w01-local-demo-v1",
            policy_hash=compute_policy_hash(RuntimePolicy()),
            status="ACTIONS_COMPLETED",
            steps=[
                StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed"),
                StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed"),
                StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed"),
                StepResult(step_id="step-4", action="download", locator="#export-csv", status="passed", dispatch_state="completed"),
            ],
            artifacts=[ArtifactRef(artifact_id="report", relative_path="sales-2026-11.csv", size_bytes=len(csv_bytes), sha256=sha)],
        )
        app.state.store.record_run_result(run_res, run_dir)

        # Unauthenticated rejected
        s_u, _, _ = _http_raw(f"{base_url}/api/v1/runs/run-art-1/artifacts/report")
        assert s_u == 401

        # Metadata list (no raw paths)
        s_m, _, meta_raw = _http_raw(f"{base_url}/api/v1/runs/run-art-1/artifacts", headers=auth_h)
        assert s_m == 200
        meta = json.loads(meta_raw.decode("utf-8"))
        assert meta["total"] == 1
        assert meta["items"][0]["display_filename"] == "sales-2026-11.csv"
        assert str(run_dir) not in meta_raw.decode("utf-8")

        # Valid download
        s_d, hdrs, dl_bytes = _http_raw(f"{base_url}/api/v1/runs/run-art-1/artifacts/report", headers=auth_h)
        assert s_d == 200
        assert dl_bytes == csv_bytes
        assert 'attachment; filename="sales-2026-11.csv"' in hdrs.get("content-disposition", "")
        assert "no-store" in hdrs.get("cache-control", "")
        assert hdrs.get("x-content-type-options") == "nosniff"

        # Missing artifact 404
        s_404, _, _ = _http_raw(f"{base_url}/api/v1/runs/run-art-1/artifacts/other", headers=auth_h)
        assert s_404 == 404

        # Tampered artifact on disk rejected (403)
        (run_dir / "sales-2026-11.csv").write_bytes(b"TAMPERED")
        s_tamp, _, _ = _http_raw(f"{base_url}/api/v1/runs/run-art-1/artifacts/report", headers=auth_h)
        assert s_tamp == 403
