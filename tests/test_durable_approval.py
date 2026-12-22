"""Durable SQLite approval tests: restart recovery, thread & cross-process concurrency (P-EXP-011)."""

from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import LocatorObservation, RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash, execute_workflow
from manorax.generator import compute_workflow_hash
from manorax.repair import evaluate_and_propose_repair
from manorax.repair_schemas import CandidateObservation
from manorax.schemas import Workflow
from manorax.store import ManoraxStore

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
FIXED_NOW = datetime(2026, 12, 22, 20, 50, 0, tzinfo=timezone.utc)


def _setup_durable_proposal(db_path: Path) -> tuple[ManoraxStore, Workflow, RuntimePolicy, Any, Workflow]:
    engine = create_sqlite_engine(db_path)
    init_database(engine)
    store = ManoraxStore(engine)
    wf = Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)
    pol = RuntimePolicy()

    store.save_initial_workflow(wf, now_utc=FIXED_NOW)
    fail_run = RunResult(
        run_id="run-dur-fail-01",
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
            StepResult(
                step_id="step-4",
                action="download",
                locator="#export-csv",
                status="failed",
                dispatch_state="not_dispatched",
                failure_code="LOCATOR_NOT_FOUND",
                source_events=copy.deepcopy(wf.steps[3].source_events),
                locator_observation=LocatorObservation(locator_type="css_id", locator_value="#export-csv", match_count=0),
            ),
        ],
        repair_eligible=True,
    )
    store.record_run_result(fail_run, db_path.parent / "fail_dir", now_utc=FIXED_NOW)

    obs = CandidateObservation(
        locator_type="css_id",
        locator_value="#download-report",
        tag="button",
        role="button",
        label="Export CSV",
        container_id="report-center-heading",
        match_count=1,
        visible=True,
        enabled=True,
        page_origin="http://127.0.0.1:8765",
        page_path="/reports",
        page_variant="v1",
    )
    ev = evaluate_and_propose_repair(fail_run, wf, pol, [obs], proposal_id="prop-dur-01", now_utc=FIXED_NOW)
    assert ev.proposal is not None and ev.candidate_revision is not None
    cand_wf = ev.candidate_revision.workflow
    store.save_candidate_revision(
        cand_wf, parent_revision_id="w01-report-download:v1", proposal=ev.proposal, now_utc=FIXED_NOW
    )
    store.save_repair_proposal(
        ev.proposal,
        original_revision_id="w01-report-download:v1",
        candidate_revision_id="w01-report-download:v2",
        now_utc=FIXED_NOW,
    )
    return store, wf, pol, ev.proposal, cand_wf


def test_durable_approval_consumed_remains_invalid_after_restart(tmp_path: Path) -> None:
    db_path = tmp_path / "approval.db"
    store, wf, pol, proposal, cand_wf = _setup_durable_proposal(db_path)
    appr = store.approval_store.issue_decision(proposal, "APPROVE", original_workflow=wf, policy=pol, now_utc=FIXED_NOW)

    # Raw nonce must not be stored in SQLite approvals table
    with store.engine.connect() as conn:
        raw_rows = conn.exec_driver_sql("SELECT nonce_digest FROM approvals").fetchall()
        assert len(raw_rows) == 1
        assert raw_rows[0][0] != appr.nonce

    consumed = store.approval_store.consume_for_execution(
        appr, proposal=proposal, original_workflow=wf, candidate_workflow=cand_wf, policy=pol, now_utc=FIXED_NOW
    )
    assert consumed.approval_id == appr.approval_id
    store.engine.dispose()

    # Reopen DB after restart -> consumed approval must remain invalid
    engine2 = create_sqlite_engine(db_path)
    init_database(engine2)
    store2 = ManoraxStore(engine2)
    try:
        res = execute_workflow(
            cand_wf,
            pol,
            tmp_path / "after-restart",
            repair_approval=appr,
            approval_store=store2.approval_store,
            repair_proposal=proposal,
            original_workflow=wf,
            now_utc=FIXED_NOW,
        )
        assert res.status == "BLOCKED"
        assert res.failure_code == "APPROVAL_REUSED"
    finally:
        engine2.dispose()


def test_thread_and_cross_process_concurrent_approval_consumption(tmp_path: Path) -> None:
    # 1. Thread-level concurrency
    db_thread = tmp_path / "thread.db"
    store_t, wf, pol, proposal, cand_wf = _setup_durable_proposal(db_thread)
    appr_t = store_t.approval_store.issue_decision(proposal, "APPROVE", original_workflow=wf, policy=pol, now_utc=FIXED_NOW)

    def _thread_try(_: int) -> bool:
        try:
            store_t.approval_store.consume_for_execution(
                appr_t, proposal=proposal, original_workflow=wf, candidate_workflow=cand_wf, policy=pol, now_utc=FIXED_NOW
            )
            return True
        except Exception:
            return False

    with ThreadPoolExecutor(max_workers=6) as pool:
        thread_results = list(pool.map(_thread_try, range(6)))
    assert thread_results.count(True) == 1
    assert thread_results.count(False) == 5
    store_t.engine.dispose()

    # 2. Real cross-process concurrency using independent Python subprocesses
    db_proc = tmp_path / "proc.db"
    store_p, wf_p, pol_p, prop_p, cand_p = _setup_durable_proposal(db_proc)
    appr_p = store_p.approval_store.issue_decision(prop_p, "APPROVE", original_workflow=wf_p, policy=pol_p, now_utc=FIXED_NOW)
    store_p.engine.dispose()

    prop_file = tmp_path / "prop.json"
    appr_file = tmp_path / "appr.json"
    wf_file = tmp_path / "wf.json"
    cand_file = tmp_path / "cand.json"
    prop_file.write_text(prop_p.model_dump_json(), encoding="utf-8")
    appr_file.write_text(appr_p.model_dump_json(), encoding="utf-8")
    wf_file.write_text(wf_p.model_dump_json(), encoding="utf-8")
    cand_file.write_text(cand_p.model_dump_json(), encoding="utf-8")

    worker_script = tmp_path / "worker.py"
    worker_script.write_text(
        "\n".join(
            [
                "import sys",
                "from datetime import datetime, timezone",
                "from pathlib import Path",
                "from manorax.database import create_sqlite_engine",
                "from manorax.store import ManoraxStore",
                "from manorax.execution_schemas import RuntimePolicy",
                "from manorax.repair_schemas import ApprovalRecord, RepairProposal",
                "from manorax.schemas import Workflow",
                "",
                "e = create_sqlite_engine(Path(sys.argv[1]))",
                "s = ManoraxStore(e)",
                "prop = RepairProposal.model_validate_json(Path(sys.argv[2]).read_text('utf-8'), strict=True)",
                "appr = ApprovalRecord.model_validate_json(Path(sys.argv[3]).read_text('utf-8'), strict=True)",
                "wf = Workflow.model_validate_json(Path(sys.argv[4]).read_text('utf-8'), strict=True)",
                "cand = Workflow.model_validate_json(Path(sys.argv[5]).read_text('utf-8'), strict=True)",
                "now = datetime(2026, 12, 22, 20, 50, 0, tzinfo=timezone.utc)",
                "try:",
                "    s.approval_store.consume_for_execution(appr, proposal=prop, original_workflow=wf, candidate_workflow=cand, policy=RuntimePolicy(), now_utc=now)",
                "    print('CONSUMED')",
                "except Exception:",
                "    print('REJECTED')",
                "finally:",
                "    e.dispose()",
            ]
        ),
        encoding="utf-8",
    )
    repo_root = str(Path(__file__).resolve().parent.parent)
    env = {**os.environ, "PYTHONPATH": repo_root}
    procs = [
        subprocess.Popen(
            [sys.executable, str(worker_script), str(db_proc), str(prop_file), str(appr_file), str(wf_file), str(cand_file)],
            cwd=repo_root,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        for _ in range(4)
    ]
    outputs = []
    for p in procs:
        out, err = p.communicate(timeout=15)
        assert p.returncode == 0, err
        outputs.append(out.strip())
    assert outputs.count("CONSUMED") == 1
    assert outputs.count("REJECTED") == 3
