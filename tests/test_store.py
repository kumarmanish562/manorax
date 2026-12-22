"""Store persistence, immutability, restart recovery, and security tests (P-EXP-011)."""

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


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def test_store_roundtrip_restart_and_audit_events(tmp_path: Path) -> None:
    db_path = tmp_path / "store.db"
    run_dir = tmp_path / "run1"
    run_dir.mkdir()
    (run_dir / "sales-2026-11.csv").write_bytes(VALID_CSV_BYTES)

    wf = _load_workflow()
    pol = RuntimePolicy()
    wf_hash = compute_workflow_hash(wf)
    pol_hash = compute_policy_hash(pol)

    engine = create_sqlite_engine(db_path)
    init_database(engine)
    store = ManoraxStore(engine)

    rev1 = store.save_initial_workflow(wf, now_utc=FIXED_NOW)
    assert rev1.revision_id == "w01-report-download:v1"
    assert rev1.workflow_hash == wf_hash

    run_res = RunResult(
        run_id="run-store-001",
        workflow_id=wf.workflow_id,
        workflow_version=1,
        workflow_hash=wf_hash,
        policy_id=pol.policy_id,
        policy_hash=pol_hash,
        status="ACTIONS_COMPLETED",
        steps=[
            StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[0].source_events)),
            StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[1].source_events)),
            StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[2].source_events)),
            StepResult(step_id="step-4", action="download", locator="#export-csv", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[3].source_events)),
        ],
        artifacts=[
            ArtifactRef(
                artifact_id="report",
                relative_path="sales-2026-11.csv",
                size_bytes=len(VALID_CSV_BYTES),
                sha256=hashlib.sha256(VALID_CSV_BYTES).hexdigest(),
            )
        ],
    )
    store.record_run_result(run_res, run_dir, now_utc=FIXED_NOW)

    ver = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=run_dir, run_registry=store.run_registry, now_utc=FIXED_NOW)
    assert ver.status == "VERIFIED"
    store.save_verification_result(ver, now_utc=FIXED_NOW)
    engine.dispose()

    # Reopen DB after restart and confirm trusted state recovery
    engine2 = create_sqlite_engine(db_path)
    init_database(engine2)
    store2 = ManoraxStore(engine2)
    try:
        recovered_wf = store2.get_workflow_revision("w01-report-download:v1")
        assert compute_workflow_hash(recovered_wf) == wf_hash
        trusted = store2.get_trusted_run("run-store-001")
        assert trusted is not None and trusted[0] == run_res

        # Missing artifact after restart blocks re-verification
        (run_dir / "sales-2026-11.csv").unlink()
        ver_after_delete = verify_run_outcome(
            run_res, workflow=recovered_wf, policy=pol, run_dir=run_dir, run_registry=store2.run_registry, now_utc=FIXED_NOW
        )
        assert ver_after_delete.status == "BLOCKED"
        assert ver_after_delete.failure_code == "ARTIFACT_PATH_INVALID"

        events = store2.list_audit_events(wf.workflow_id)
        assert [e.event_type for e in events] == ["WORKFLOW_CREATED", "EXECUTION_COMPLETED", "VERIFICATION_COMPLETED"]
    finally:
        engine2.dispose()


def test_store_rejects_conflicting_duplicates_and_sql_injection_strings(tmp_path: Path) -> None:
    engine = create_sqlite_engine(tmp_path / "sec.db")
    init_database(engine)
    store = ManoraxStore(engine)
    try:
        wf = _load_workflow()
        store.save_initial_workflow(wf)

        other_wf = wf.model_copy(update={"source_session_id": "different-session-99"})
        with pytest.raises(PersistenceConflictError):
            store.save_initial_workflow(other_wf)

        # SQL injection payload treated strictly as literal data
        store.record_abstention(workflow_id=wf.workflow_id, run_id="r1'; DROP TABLE workflows; --", reason="test")
        assert store.get_active_revision(wf.workflow_id).revision_id == "w01-report-download:v1"

        # Untrusted RunResult with wrong workflow_hash rejected
        bad_run = RunResult(
            run_id="run-bad-hash",
            workflow_id=wf.workflow_id,
            workflow_version=1,
            workflow_hash="0" * 64,
            policy_id="w01-local-demo-v1",
            policy_hash="1" * 64,
            status="FAILED",
            steps=[],
        )
        with pytest.raises(PersistenceError):
            store.record_run_result(bad_run, tmp_path)
    finally:
        engine.dispose()
