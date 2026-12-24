"""End-to-end real Chromium + SQLite persistence integration tests (P-EXP-011)."""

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

from fixture.app import create_app
from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.generator import compute_workflow_hash
from manorax.repair import discover_v2_candidates, evaluate_and_propose_repair
from manorax.revision_service import promote_verified_candidate, rollback_active_revision
from manorax.schemas import Workflow
from manorax.store import ManoraxStore, PersistenceError
from manorax.verifier import verify_run_outcome

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) != 0


def _wait_port_free(port: int, timeout: float = 15.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if _is_port_free(port):
            return True
        time.sleep(0.1)
    return _is_port_free(port)


@contextmanager
def _run_fixture_8765() -> Iterator[Any]:
    if not _wait_port_free(8765):
        pytest.skip("Port 8765 is already in use; skipping 127.0.0.1:8765 browser test.")
    app = create_app(default_variant="v1", force_variant=None)
    config = uvicorn.Config(
        app,
        host="127.0.0.1",
        port=8765,
        log_level="warning",
        timeout_graceful_shutdown=1,
    )
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=1.0) as resp:
                if resp.status == 200:
                    break
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(0.05)
    else:
        server.should_exit = True
        server.force_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError("Fixture server failed to start on 127.0.0.1:8765")

    try:
        yield app
    finally:
        server.should_exit = True
        server.force_exit = True
        for srv in getattr(server, "servers", []):
            srv.close()
        thread.join(timeout=5.0)
        _wait_port_free(8765, timeout=5.0)


def test_full_real_browser_persistence_promotion_restart_and_rollback(tmp_path: Path) -> None:
    db_path = tmp_path / "manorax_e2e.db"
    engine = create_sqlite_engine(db_path)
    init_database(engine)
    store = ManoraxStore(engine)

    orig_wf = _load_workflow()
    orig_hash = compute_workflow_hash(orig_wf)
    pol = RuntimePolicy()

    store.save_initial_workflow(orig_wf)

    with _run_fixture_8765() as app:
        # 1. V1 execution + persistence + verification
        v1_dir = tmp_path / "v1"
        v1_run = execute_workflow(orig_wf, pol, v1_dir, run_id="e2e-p11-v1", run_registry=store.run_registry)
        assert v1_run.status == "ACTIONS_COMPLETED"
        v1_ver = verify_run_outcome(v1_run, workflow=orig_wf, policy=pol, run_dir=v1_dir, run_registry=store.run_registry)
        assert v1_ver.status == "VERIFIED"
        store.save_verification_result(v1_ver)

        # 2. V2 failure + discovery + proposal + candidate revision
        app.state.force_variant = "v2"
        v2_fail = execute_workflow(orig_wf, pol, tmp_path / "v2-fail", run_id="e2e-p11-fail", run_registry=store.run_registry)
        assert v2_fail.failure_code == "LOCATOR_NOT_FOUND"

        obs = discover_v2_candidates(pol)
        ev = evaluate_and_propose_repair(v2_fail, orig_wf, pol, obs)
        assert ev.proposal is not None and ev.candidate_revision is not None
        cand_wf = ev.candidate_revision.workflow
        store.save_candidate_revision(cand_wf, parent_revision_id="w01-report-download:v1", proposal=ev.proposal)
        store.save_repair_proposal(
            ev.proposal, original_revision_id="w01-report-download:v1", candidate_revision_id="w01-report-download:v2"
        )

        # 3. Simulated human approval + durable atomic consumption + repaired execution + verification + promotion
        appr = store.approval_store.issue_decision(ev.proposal, "APPROVE", original_workflow=orig_wf, policy=pol)
        rep_dir = tmp_path / "v2-rep"
        rep_run = execute_workflow(
            cand_wf,
            pol,
            rep_dir,
            run_id="e2e-p11-rep",
            repair_approval=appr,
            approval_store=store.approval_store,
            repair_proposal=ev.proposal,
            original_workflow=orig_wf,
            run_registry=store.run_registry,
        )
        assert rep_run.status == "ACTIONS_COMPLETED"

        rep_ver = verify_run_outcome(
            rep_run,
            workflow=cand_wf,
            policy=pol,
            run_dir=rep_dir,
            run_registry=store.run_registry,
            repair_proposal=ev.proposal,
            repair_approval=appr,
        )
        assert rep_ver.status == "VERIFIED" and rep_ver.promotion_eligible is True
        store.save_verification_result(rep_ver)

        promoted = promote_verified_candidate(
            store,
            workflow_id=orig_wf.workflow_id,
            candidate_revision_id="w01-report-download:v2",
            verification_id=rep_ver.verification_id,
            policy=pol,
            expected_active_revision_id="w01-report-download:v1",
        )
        assert promoted.revision_id == "w01-report-download:v2"
        assert store.get_active_revision(orig_wf.workflow_id).revision_id == "w01-report-download:v2"
        assert compute_workflow_hash(store.get_workflow_revision("w01-report-download:v1")) == orig_hash
    engine.dispose()

    # 4. Reopen DB after restart -> verify state, block approval reuse, rollback to v1
    engine2 = create_sqlite_engine(db_path)
    init_database(engine2)
    store2 = ManoraxStore(engine2)
    try:
        assert store2.get_active_revision(orig_wf.workflow_id).revision_id == "w01-report-download:v2"
        reuse = execute_workflow(
            cand_wf,
            pol,
            tmp_path / "reuse",
            run_id="e2e-p11-reuse",
            repair_approval=appr,
            approval_store=store2.approval_store,
            repair_proposal=ev.proposal,
            original_workflow=orig_wf,
            run_registry=store2.run_registry,
        )
        assert reuse.status == "BLOCKED" and reuse.failure_code == "APPROVAL_REUSED"

        rolled = rollback_active_revision(
            store2,
            workflow_id=orig_wf.workflow_id,
            target_revision_id="w01-report-download:v1",
            expected_active_revision_id="w01-report-download:v2",
            authorized_by="owner",
        )
        assert rolled.revision_id == "w01-report-download:v1"
        assert store2.get_active_revision(orig_wf.workflow_id).revision_id == "w01-report-download:v1"
        events = [e.event_type for e in store2.list_audit_events(orig_wf.workflow_id)]
        assert "REVISION_PROMOTED" in events and "REVISION_ROLLED_BACK" in events
    finally:
        engine2.dispose()


def test_wrong_output_persistence_cannot_promote(tmp_path: Path) -> None:
    engine = create_sqlite_engine(tmp_path / "wrong.db")
    init_database(engine)
    store = ManoraxStore(engine)
    orig_wf = _load_workflow()
    pol = RuntimePolicy()
    store.save_initial_workflow(orig_wf)

    try:
        with _run_fixture_8765() as app:
            app.state.force_variant = "wrong-output"
            wrong_dir = tmp_path / "wrong"
            run_res = execute_workflow(orig_wf, pol, wrong_dir, run_id="e2e-p11-wrong", run_registry=store.run_registry)
            assert run_res.status == "ACTIONS_COMPLETED"

            ver = verify_run_outcome(run_res, workflow=orig_wf, policy=pol, run_dir=wrong_dir, run_registry=store.run_registry)
            assert ver.status == "NOT_VERIFIED"
            store.save_verification_result(ver)
            assert store.get_active_revision(orig_wf.workflow_id).revision_id == "w01-report-download:v1"
    finally:
        engine.dispose()
