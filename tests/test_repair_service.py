"""Automated unit & integration tests for RepairService, ApprovalVault, and repair boundaries."""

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

import pytest
import uvicorn

from fixture.app import create_app as create_fixture_app
from manorax.api.services.repair_service import (
    ApprovalVault,
    ProposalNotFoundError,
    ProposalStateConflictError,
    RepairAbstentionError,
    RepairNotEligibleError,
    RepairService,
)
from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash, execute_workflow
from manorax.generator import canonical_workflow_json, compute_workflow_hash
from manorax.repair import build_repaired_candidate_workflow
from manorax.repair_schemas import CandidateObservation
from manorax.schemas import Workflow
from manorax.store import ManoraxStore

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_wf() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


@contextmanager
def _run_fixture_8765(default_variant: str = "v2") -> Iterator[str]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        if sock.connect_ex(("127.0.0.1", 8765)) == 0:
            pytest.skip("Port 8765 is already in use.")
    app = create_fixture_app(default_variant=default_variant, force_variant=default_variant)
    config = uvicorn.Config(app, host="127.0.0.1", port=8765, log_level="warning")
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
        thread.join(timeout=2.0)
        raise RuntimeError("Fixture server failed to start on 8765")
    try:
        yield "http://127.0.0.1:8765"
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


def test_repair_service_v1_to_v2_proposal_idempotency_and_decisions(tmp_path: Path) -> None:
    with _run_fixture_8765("v2"):
        engine = create_sqlite_engine(tmp_path / "repair_svc.db")
        init_database(engine)
        store = ManoraxStore(engine)
        vault = ApprovalVault()
        wf = _load_wf()
        store.save_initial_workflow(wf)
        orig_hash = compute_workflow_hash(wf)

        run_dir = tmp_path / "run_v2_fail"
        failed_res = execute_workflow(wf, RuntimePolicy(), run_dir, run_id="run-v2-fail", run_registry=None)
        assert failed_res.status == "FAILED"
        assert failed_res.failure_code == "LOCATOR_NOT_FOUND"
        store.record_run_result(failed_res, run_dir)

        svc = RepairService(store, vault)
        detail, created = svc.generate_proposal_for_run("run-v2-fail")
        assert created is True
        assert detail.score == 100
        assert detail.original_locator == "#export-csv"
        assert detail.proposed_locator == "#download-report"
        assert detail.original_workflow_hash == orig_hash
        assert detail.lifecycle_status == "AWAITING_APPROVAL"

        # Duplicate call returns existing proposal idempotently
        detail_dup, created_dup = svc.generate_proposal_for_run("run-v2-fail")
        assert created_dup is False
        assert detail_dup.proposal_id == detail.proposal_id

        # Explicit APPROVE stores nonce in vault, never in response
        appr = svc.decide_proposal(detail.proposal_id, "APPROVE")
        assert appr.decision == "APPROVE"
        assert appr.lifecycle_status == "APPROVED"
        assert not hasattr(appr, "nonce")
        stored_rec = vault.get(appr.approval_id)
        assert stored_rec is not None and len(stored_rec.nonce) >= 16

        # Repeated decision rejected
        with pytest.raises(ProposalStateConflictError):
            svc.decide_proposal(detail.proposal_id, "DENY")

        with pytest.raises(ProposalNotFoundError):
            svc.get_proposal_detail("prop-missing")

        engine.dispose()


def test_repair_service_rejects_successful_v2_to_v3_and_ambiguous(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    engine = create_sqlite_engine(tmp_path / "repair_neg.db")
    init_database(engine)
    store = ManoraxStore(engine)
    vault = ApprovalVault()
    wf = _load_wf()
    store.save_initial_workflow(wf)
    wf_hash = compute_workflow_hash(wf)
    policy = RuntimePolicy()
    pol_hash = compute_policy_hash(policy)

    # 1. Successful run rejected
    ok_res = RunResult(
        run_id="run-ok",
        workflow_id=wf.workflow_id,
        workflow_version=1,
        workflow_hash=wf_hash,
        policy_id=policy.policy_id,
        policy_hash=pol_hash,
        status="ACTIONS_COMPLETED",
        steps=[StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed")],
    )
    store.record_run_result(ok_res, tmp_path / "run_ok")
    svc = RepairService(store, vault, policy=policy)
    with pytest.raises(RepairNotEligibleError):
        svc.generate_proposal_for_run("run-ok")

    # 2. Unsupported V2-to-V3 failure rejected (version > 1)
    cand_v2 = build_repaired_candidate_workflow(wf, "#download-report")
    with store.session_factory() as s:
        from manorax.db_models import WorkflowRevisionModel

        s.add(
            WorkflowRevisionModel(
                revision_id="w01-report-download:v2",
                workflow_id=wf.workflow_id,
                version=2,
                workflow_hash=compute_workflow_hash(cand_v2),
                parent_revision_id="w01-report-download:v1",
                repair_proposal_id=None,
                lifecycle_status="PROMOTED",
                workflow_json=canonical_workflow_json(cand_v2),
                created_at="2026-12-23T00:00:00Z",
            )
        )
        s.commit()

    v2_fail = RunResult(
        run_id="run-v2-v3",
        workflow_id=wf.workflow_id,
        workflow_version=2,
        workflow_hash=compute_workflow_hash(cand_v2),
        policy_id=policy.policy_id,
        policy_hash=pol_hash,
        status="FAILED",
        failed_step_id="step-4",
        failure_code="LOCATOR_NOT_FOUND",
        steps=[
            StepResult(
                step_id="step-4",
                action="download",
                locator="#download-report",
                status="failed",
                dispatch_state="not_dispatched",
                failure_code="LOCATOR_NOT_FOUND",
            )
        ],
    )
    store.record_run_result(v2_fail, tmp_path / "run_v2_v3")
    with pytest.raises(RepairNotEligibleError):
        svc.generate_proposal_for_run("run-v2-v3")

    # 3. Ambiguous discovery abstains and creates no proposal
    v1_fail = RunResult(
        run_id="run-v1-ambig",
        workflow_id=wf.workflow_id,
        workflow_version=1,
        workflow_hash=wf_hash,
        policy_id=policy.policy_id,
        policy_hash=pol_hash,
        status="FAILED",
        failed_step_id="step-4",
        failure_code="LOCATOR_NOT_FOUND",
        steps=[
            StepResult(
                step_id="step-4",
                action="download",
                locator="#export-csv",
                status="failed",
                dispatch_state="not_dispatched",
                failure_code="LOCATOR_NOT_FOUND",
            )
        ],
        repair_eligible=True,
    )
    store.record_run_result(v1_fail, tmp_path / "run_v1_ambig")

    ambig_obs = [
        CandidateObservation(
            locator_value="#btn-a",
            tag="button",
            role="button",
            label="Export CSV",
            container_id="report-center-heading",
            match_count=1,
            visible=True,
            enabled=True,
            page_origin=policy.allowed_origin,
            page_path=policy.allowed_path,
            page_variant="v2",
        ),
        CandidateObservation(
            locator_value="#btn-b",
            tag="button",
            role="button",
            label="Export CSV",
            container_id="report-center-heading",
            match_count=1,
            visible=True,
            enabled=True,
            page_origin=policy.allowed_origin,
            page_path=policy.allowed_path,
            page_variant="v2",
        ),
    ]
    monkeypatch.setattr("manorax.api.services.repair_service.discover_v2_candidates", lambda *a, **kw: ambig_obs)
    with pytest.raises(RepairAbstentionError):
        svc.generate_proposal_for_run("run-v1-ambig")
    assert store.get_repair_proposal_by_run("run-v1-ambig") is None
    engine.dispose()
