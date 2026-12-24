"""Verified revision promotion and controlled rollback tests (P-EXP-011)."""

from __future__ import annotations

import copy
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import ArtifactRef, LocatorObservation, RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.repair import evaluate_and_propose_repair
from manorax.repair_schemas import CandidateObservation
from manorax.revision_service import promote_verified_candidate, rollback_active_revision
from manorax.schemas import Workflow
from manorax.store import ManoraxStore, PersistenceConflictError, PersistenceError
from manorax.verifier import verify_run_outcome

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
FIXED_NOW = datetime(2026, 12, 22, 20, 50, 0, tzinfo=timezone.utc)
VALID_CSV_BYTES = (
    "report_id,period,category,region,amount\n"
    "RPT-001,2026-11,sales,North,12500\n"
    "RPT-002,2026-11,sales,South,9800\n"
    "RPT-003,2026-11,sales,West,15600\n"
).encode("utf-8")


def _setup_verified_candidate(tmp_path: Path) -> tuple[ManoraxStore, Workflow, Workflow, RuntimePolicy, str]:
    engine = create_sqlite_engine(tmp_path / "rev.db")
    init_database(engine)
    store = ManoraxStore(engine)
    wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
    pol = RuntimePolicy()
    store.save_initial_workflow(wf, now_utc=FIXED_NOW)

    fail_run = RunResult(
        run_id="run-rev-fail",
        workflow_id=wf.workflow_id,
        workflow_version=1,
        workflow_hash=compute_workflow_hash(wf),
        policy_id=pol.policy_id,
        policy_hash=compute_policy_hash(pol),
        status="FAILED",
        failed_step_id="step-4",
        failure_code="LOCATOR_NOT_FOUND",
        steps=[
            StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[0].source_events)),
            StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[1].source_events)),
            StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[2].source_events)),
            StepResult(step_id="step-4", action="download", locator="#export-csv", status="failed", dispatch_state="not_dispatched", failure_code="LOCATOR_NOT_FOUND", source_events=copy.deepcopy(wf.steps[3].source_events), locator_observation=LocatorObservation(locator_type="css_id", locator_value="#export-csv", match_count=0)),
        ],
        repair_eligible=True,
    )
    store.record_run_result(fail_run, tmp_path / "fail_dir", now_utc=FIXED_NOW)

    obs = CandidateObservation(
        locator_type="css_id", locator_value="#download-report", tag="button", role="button",
        label="Export CSV", container_id="report-center-heading", match_count=1, visible=True, enabled=True,
        page_origin="http://127.0.0.1:8765", page_path="/reports", page_variant="v1",
    )
    ev = evaluate_and_propose_repair(fail_run, wf, pol, [obs], proposal_id="prop-rev-01", now_utc=FIXED_NOW)
    assert ev.proposal is not None and ev.candidate_revision is not None
    cand_wf = ev.candidate_revision.workflow
    store.save_candidate_revision(cand_wf, parent_revision_id="w01-report-download:v1", proposal=ev.proposal, now_utc=FIXED_NOW)
    store.save_repair_proposal(ev.proposal, original_revision_id="w01-report-download:v1", candidate_revision_id="w01-report-download:v2", now_utc=FIXED_NOW)

    appr = store.approval_store.issue_decision(ev.proposal, "APPROVE", original_workflow=wf, policy=pol, approval_id="appr-rev-01", now_utc=FIXED_NOW)
    store.approval_store.consume_for_execution(appr, proposal=ev.proposal, original_workflow=wf, candidate_workflow=cand_wf, policy=pol, now_utc=FIXED_NOW)

    rep_dir = tmp_path / "rep_dir"
    rep_dir.mkdir()
    (rep_dir / "sales-2026-11.csv").write_bytes(VALID_CSV_BYTES)
    rep_run = RunResult(
        run_id="run-rev-rep",
        workflow_id=cand_wf.workflow_id,
        workflow_version=2,
        workflow_hash=compute_workflow_hash(cand_wf),
        policy_id=pol.policy_id,
        policy_hash=compute_policy_hash(pol),
        status="ACTIONS_COMPLETED",
        steps=[
            StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed", source_events=copy.deepcopy(cand_wf.steps[0].source_events)),
            StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed", source_events=copy.deepcopy(cand_wf.steps[1].source_events)),
            StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed", source_events=copy.deepcopy(cand_wf.steps[2].source_events)),
            StepResult(step_id="step-4", action="download", locator="#download-report", status="passed", dispatch_state="completed", source_events=copy.deepcopy(cand_wf.steps[3].source_events)),
        ],
        artifacts=[ArtifactRef(artifact_id="report", relative_path="sales-2026-11.csv", size_bytes=len(VALID_CSV_BYTES), sha256=hashlib.sha256(VALID_CSV_BYTES).hexdigest())],
        repair_proposal_id=ev.proposal.proposal_id,
        approval_id=appr.approval_id,
    )
    store.record_run_result(rep_run, rep_dir, now_utc=FIXED_NOW)
    ver = verify_run_outcome(
        rep_run, workflow=cand_wf, policy=pol, run_dir=rep_dir, run_registry=store.run_registry,
        repair_proposal=ev.proposal, repair_approval=appr, verification_id="ver-rev-01", now_utc=FIXED_NOW,
    )
    assert ver.status == "VERIFIED" and ver.promotion_eligible is True
    store.save_verification_result(ver, now_utc=FIXED_NOW)
    return store, wf, cand_wf, pol, ver.verification_id


def test_promote_verified_candidate_and_controlled_rollback(tmp_path: Path) -> None:
    store, orig_wf, cand_wf, pol, ver_id = _setup_verified_candidate(tmp_path)
    try:
        # Stale expected_active_revision_id rejected
        with pytest.raises(PersistenceConflictError):
            promote_verified_candidate(
                store, workflow_id=orig_wf.workflow_id, candidate_revision_id="w01-report-download:v2",
                verification_id=ver_id, policy=pol, expected_active_revision_id="w01-report-download:v99", now_utc=FIXED_NOW,
            )

        promoted = promote_verified_candidate(
            store, workflow_id=orig_wf.workflow_id, candidate_revision_id="w01-report-download:v2",
            verification_id=ver_id, policy=pol, expected_active_revision_id="w01-report-download:v1", now_utc=FIXED_NOW,
        )
        assert promoted.revision_id == "w01-report-download:v2"
        assert store.get_active_revision(orig_wf.workflow_id).revision_id == "w01-report-download:v2"

        # Original v1 content & hash preserved
        v1_loaded = store.get_workflow_revision("w01-report-download:v1")
        assert compute_workflow_hash(v1_loaded) == compute_workflow_hash(orig_wf)

        # Unauthorized / unknown / cross-workflow rollback rejected
        with pytest.raises(PersistenceError):
            rollback_active_revision(
                store,
                workflow_id=orig_wf.workflow_id,
                target_revision_id="w01-report-download:v1",
                expected_active_revision_id="w01-report-download:v2",
                authorized_by="",
            )
        with pytest.raises(PersistenceError):
            rollback_active_revision(
                store,
                workflow_id=orig_wf.workflow_id,
                target_revision_id="w01-report-download:v99",
                expected_active_revision_id="w01-report-download:v2",
                authorized_by="owner",
            )

        # Valid rollback to v1
        rolled = rollback_active_revision(
            store,
            workflow_id=orig_wf.workflow_id,
            target_revision_id="w01-report-download:v1",
            expected_active_revision_id="w01-report-download:v2",
            authorized_by="owner",
            now_utc=FIXED_NOW,
        )
        assert rolled.revision_id == "w01-report-download:v1"
        assert store.get_active_revision(orig_wf.workflow_id).revision_id == "w01-report-download:v1"

        events = [e.event_type for e in store.list_audit_events(orig_wf.workflow_id)]
        assert "REVISION_PROMOTED" in events
        assert "REVISION_ROLLED_BACK" in events
    finally:
        store.engine.dispose()
