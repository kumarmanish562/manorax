"""Automated tests for AuthorizationService Option B provenance, binding, and invalidation."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from manorax.authorization import AuthorizationService, PromotedAuthorizationError
from manorax.database import create_sqlite_engine, init_database
from manorax.db_models import ExecutionReservationModel, WorkflowModel, WorkflowRevisionModel
from manorax.execution_schemas import ArtifactRef, RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.repair import build_repaired_candidate_workflow, compute_proposal_hash
from manorax.repair_schemas import RepairProposal, ScoreBreakdown
from manorax.revision_service import promote_verified_candidate, rollback_active_revision
from manorax.schemas import Workflow
from manorax.store import ManoraxStore
from manorax.verification_schemas import ExpectedReportRecord, OutcomeSpecification, W01_OUTCOME_SPEC
from manorax.verifier import verify_run_outcome

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
ORACLE_CSV_PATH = Path(__file__).resolve().parent / "fixtures" / "sales-2026-11.csv"


def _setup_promoted_v2(tmp_path: Path) -> tuple[ManoraxStore, Workflow, Workflow, RuntimePolicy, str]:
    engine = create_sqlite_engine(tmp_path / "auth.db")
    init_database(engine)
    store = ManoraxStore(engine)
    wf_v1 = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
    store.save_initial_workflow(wf_v1)
    pol = RuntimePolicy()
    pol_hash = compute_policy_hash(pol)
    v1_hash = compute_workflow_hash(wf_v1)

    # Failed V2 run
    fail_run = RunResult(
        run_id="run-v2-fail",
        workflow_id=wf_v1.workflow_id,
        workflow_version=1,
        workflow_hash=v1_hash,
        policy_id=pol.policy_id,
        policy_hash=pol_hash,
        status="FAILED",
        failed_step_id="step-4",
        failure_code="LOCATOR_NOT_FOUND",
        steps=[StepResult(step_id="step-4", action="download", locator="#export-csv", status="failed", dispatch_state="not_dispatched", failure_code="LOCATOR_NOT_FOUND")],
        repair_eligible=True,
    )
    store.record_run_result(fail_run, tmp_path / "fail_dir")

    cand_v2 = build_repaired_candidate_workflow(wf_v1, "#download-report")
    v2_hash = compute_workflow_hash(cand_v2)
    now_str = "2026-12-23T00:00:00Z"
    exp_str = "2099-12-23T00:00:00Z"
    prop_body = {
        "schema_version": "0.1.0",
        "proposal_id": "prop-001",
        "failed_run_id": "run-v2-fail",
        "workflow_id": wf_v1.workflow_id,
        "original_workflow_version": 1,
        "original_workflow_hash": v1_hash,
        "policy_id": pol.policy_id,
        "policy_hash": pol_hash,
        "failed_step_id": "step-4",
        "original_locator": "#export-csv",
        "proposed_locator": "#download-report",
        "candidate_workflow_hash": v2_hash,
        "score": 100,
        "score_breakdown": ScoreBreakdown(
            semantic_role_compatibility=20,
            intended_action_compatibility=25,
            approved_label_similarity=20,
            approved_container_context=15,
            locator_metadata_compatibility=10,
            visibility_and_enabled_state=10,
            total_score=100,
        ).model_dump(mode="python"),
        "next_best_score": None,
        "separation_margin": None,
        "hard_gates": [],
        "created_at": now_str,
        "expires_at": exp_str,
        "status": "AWAITING_APPROVAL",
    }
    prop_body["proposal_hash"] = compute_proposal_hash(prop_body)
    proposal = RepairProposal.model_validate(prop_body, strict=True)
    store.save_candidate_revision(cand_v2, parent_revision_id="w01-report-download:v1", proposal=proposal)
    store.save_repair_proposal(proposal, original_revision_id="w01-report-download:v1", candidate_revision_id="w01-report-download:v2")

    appr = store.approval_store.issue_decision(proposal, "APPROVE", original_workflow=wf_v1, policy=pol, approval_id="appr-001")
    store.approval_store.consume_for_execution(appr, proposal=proposal, original_workflow=wf_v1, candidate_workflow=cand_v2, policy=pol)

    rep_dir = tmp_path / "rep_dir"
    rep_dir.mkdir()
    csv_bytes = ORACLE_CSV_PATH.read_bytes()
    (rep_dir / "sales-2026-11.csv").write_bytes(csv_bytes)
    rep_run = RunResult(
        run_id="run-v2-rep",
        workflow_id=wf_v1.workflow_id,
        workflow_version=2,
        workflow_hash=v2_hash,
        policy_id=pol.policy_id,
        policy_hash=pol_hash,
        status="ACTIONS_COMPLETED",
        repair_proposal_id="prop-001",
        approval_id="appr-001",
        steps=[
            StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed"),
            StepResult(step_id="step-4", action="download", locator="#download-report", status="passed", dispatch_state="completed"),
        ],
        artifacts=[ArtifactRef(artifact_id="report", relative_path="sales-2026-11.csv", size_bytes=len(csv_bytes), sha256=hashlib.sha256(csv_bytes).hexdigest())],
    )
    store.record_run_result(rep_run, rep_dir)
    ver = verify_run_outcome(
        rep_run,
        workflow=cand_v2,
        policy=pol,
        run_dir=rep_dir,
        run_registry=store.run_registry,
        repair_proposal=proposal,
        repair_approval=appr,
    )
    assert ver.status == "VERIFIED" and ver.promotion_eligible is True
    store.save_verification_result(ver)
    promote_verified_candidate(
        store,
        workflow_id=wf_v1.workflow_id,
        candidate_revision_id="w01-report-download:v2",
        verification_id=ver.verification_id,
        policy=pol,
    )
    return store, wf_v1, cand_v2, pol, ver.verification_id


def test_option_b_issue_consume_replay_and_invalidation(tmp_path: Path) -> None:
    store, wf_v1, cand_v2, pol, _ = _setup_promoted_v2(tmp_path)
    try:
        ctx = AuthorizationService.issue_promoted_reservation_and_job(
            store,
            workflow_id=wf_v1.workflow_id,
            job_id="job-optb-1",
            reservation_id="res-optb-1",
            policy=pol,
        )
        assert ctx.authorization_mode == "PROMOTED_REVISION"

        # Policy change invalidates claim
        changed_pol = pol.model_copy(update={"action_timeout_ms": 2500})
        with pytest.raises(PromotedAuthorizationError):
            AuthorizationService.consume_promoted_authorization(store, ctx, workflow=cand_v2, policy=changed_pol)

        # Outcome spec change invalidates claim
        bad_spec = OutcomeSpecification(
            spec_id="sales-2026-11",
            spec_version="0.1.0",
            expected_filename="sales-2026-11.csv",
            expected_headers=W01_OUTCOME_SPEC.expected_headers,
            expected_period="2026-11",
            expected_category="sales",
            expected_row_count=3,
            expected_total_amount=W01_OUTCOME_SPEC.expected_total_amount,
            expected_records=(ExpectedReportRecord("RPT-001", "2026-11", "sales", "North", W01_OUTCOME_SPEC.expected_total_amount),),
        )
        with pytest.raises(PromotedAuthorizationError):
            AuthorizationService.consume_promoted_authorization(store, ctx, workflow=cand_v2, policy=pol, outcome_spec=bad_spec)

        # Valid atomic claim succeeds once
        claimed = AuthorizationService.consume_promoted_authorization(store, ctx, workflow=cand_v2, policy=pol)
        assert claimed.reservation_id == "res-optb-1"

        # Replay rejected (APPROVAL_REUSED)
        with pytest.raises(PromotedAuthorizationError) as exc_info:
            AuthorizationService.consume_promoted_authorization(store, ctx, workflow=cand_v2, policy=pol)
        assert exc_info.value.failure_code == "APPROVAL_REUSED"

        # Complete reservation, then rollback to v1 -> stale/inactive v2 authorization rejected
        store.complete_job_and_release_reservation(job_id="job-optb-1", reservation_id="res-optb-1", job_status="COMPLETED")
        rollback_active_revision(
            store,
            workflow_id=wf_v1.workflow_id,
            target_revision_id="w01-report-download:v1",
            expected_active_revision_id="w01-report-download:v2",
            authorized_by="owner",
        )
        with pytest.raises(PromotedAuthorizationError):
            AuthorizationService.issue_promoted_reservation_and_job(
                store,
                workflow_id=wf_v1.workflow_id,
                job_id="job-optb-2",
                reservation_id="res-optb-2",
                policy=pol,
            )
    finally:
        store.engine.dispose()


def test_unpromoted_or_tampered_provenance_rejected(tmp_path: Path) -> None:
    store, wf_v1, cand_v2, pol, _ = _setup_promoted_v2(tmp_path)
    try:
        # Expired reservation rejected
        ctx = AuthorizationService.issue_promoted_reservation_and_job(
            store,
            workflow_id=wf_v1.workflow_id,
            job_id="job-exp",
            reservation_id="res-exp",
            policy=pol,
            ttl_seconds=10,
            now_utc=datetime(2026, 12, 23, 0, 0, 0, tzinfo=timezone.utc),
        )
        with pytest.raises(PromotedAuthorizationError) as exc_exp:
            AuthorizationService.consume_promoted_authorization(
                store,
                ctx,
                workflow=cand_v2,
                policy=pol,
                now_utc=datetime(2026, 12, 23, 0, 1, 0, tzinfo=timezone.utc),
            )
        assert exc_exp.value.failure_code == "APPROVAL_EXPIRED"

        # Tampered token rejected
        bad_ctx = ctx.model_copy(update={"request_auth_token": "tampered-token-1234567890"})
        with pytest.raises(PromotedAuthorizationError):
            AuthorizationService.consume_promoted_authorization(
                store,
                bad_ctx,
                workflow=cand_v2,
                policy=pol,
                now_utc=datetime(2026, 12, 23, 0, 0, 5, tzinfo=timezone.utc),
            )

        # Clean up reservation and test unpromoted status rejection
        store.complete_job_and_release_reservation(job_id="job-exp", reservation_id="res-exp", job_status="FAILED")
        with store.session_factory() as s:
            rev = s.get(WorkflowRevisionModel, "w01-report-download:v2")
            assert rev is not None
            rev.lifecycle_status = "VERIFIED"
            s.commit()
        with pytest.raises(PromotedAuthorizationError):
            AuthorizationService.issue_promoted_reservation_and_job(
                store,
                workflow_id=wf_v1.workflow_id,
                job_id="job-unprom",
                reservation_id="res-unprom",
                policy=pol,
            )
    finally:
        store.engine.dispose()
