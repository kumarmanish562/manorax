"""Positive and negative tests for P-EXP-007 explicit human approval enforcement."""

from __future__ import annotations

import copy
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from manorax.approval import ApprovalStore
from manorax.execution_schemas import LocatorObservation, RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash, execute_workflow
from manorax.generator import compute_workflow_hash
from manorax.repair import evaluate_and_propose_repair
from manorax.repair_schemas import ApprovalRecord, CandidateObservation, RepairProposal
from manorax.schemas import Workflow

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
FIXED_NOW = datetime(2026, 12, 22, 20, 30, 0, tzinfo=timezone.utc)


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _setup_proposal() -> tuple[Workflow, RuntimePolicy, RepairProposal, Workflow]:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_res = RunResult(
        run_id="run-v2-fail-001",
        workflow_id=wf.workflow_id,
        workflow_version=wf.version,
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
    eval_res = evaluate_and_propose_repair(run_res, wf, pol, [obs], proposal_id="prop-appr-01", now_utc=FIXED_NOW)
    assert eval_res.proposal is not None and eval_res.candidate_revision is not None
    return wf, pol, eval_res.proposal, eval_res.candidate_revision.workflow


class _FakeDownload:
    suggested_filename = "sales-2026-11.csv"

    def save_as(self, path: str) -> None:
        Path(path).write_text("report_id,period,category,region,amount\n", encoding="utf-8")


class _FakeLocator:
    def __init__(self, tag: str, role: str) -> None:
        self._tag = tag
        self._role = role

    def count(self) -> int:
        return 1

    def evaluate(self, _script: str, timeout: int = 1000) -> dict[str, Any]:
        return {"tag": self._tag, "role": self._role}

    def is_visible(self, timeout: int = 1000) -> bool:
        return True

    def is_enabled(self, timeout: int = 1000) -> bool:
        return True


class _FakePage:
    def __init__(self, *, raise_on_click: Exception | None = None) -> None:
        self.url = "http://127.0.0.1:8765/reports?variant=v1"
        self.click_calls = 0
        self._raise_on_click = raise_on_click

    def goto(self, url: str, wait_until: str = "networkidle", timeout: int = 3000) -> Any:
        return None

    def locator(self, selector: str) -> Any:
        if selector in {"#report-period", "#report-type"}:
            return _FakeLocator("select", "combobox")
        if selector == "#download-report":
            return _FakeLocator("button", "button")
        return type("_Empty", (), {"count": lambda self: 0})()

    def select_option(self, selector: str, value: str, timeout: int = 3000) -> None:
        return None

    def expect_download(self, timeout: int = 3000) -> Any:
        class _Ctx:
            def __enter__(self) -> Any:
                return self

            def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
                return False

            @property
            def value(self) -> Any:
                return _FakeDownload()

        return _Ctx()

    def click(self, selector: str, timeout: int = 3000) -> None:
        self.click_calls += 1
        if self._raise_on_click:
            raise self._raise_on_click


def test_valid_approval_executes_once_and_blocks_reuse(tmp_path: Path) -> None:
    orig_wf, pol, proposal, cand_wf = _setup_proposal()
    store = ApprovalStore()
    appr = store.issue_decision(proposal, "APPROVE", original_workflow=orig_wf, policy=pol, now_utc=FIXED_NOW)
    page = _FakePage()

    res = execute_workflow(
        cand_wf,
        pol,
        tmp_path / "run1",
        page_override=page,
        repair_approval=appr,
        approval_store=store,
        repair_proposal=proposal,
        original_workflow=orig_wf,
        now_utc=FIXED_NOW,
    )
    assert res.status == "ACTIONS_COMPLETED"
    assert res.repair_proposal_id == proposal.proposal_id
    assert res.approval_id == appr.approval_id
    assert page.click_calls == 1

    # Reuse blocked
    page2 = _FakePage()
    reuse = execute_workflow(
        cand_wf,
        pol,
        tmp_path / "run2",
        page_override=page2,
        repair_approval=appr,
        approval_store=store,
        repair_proposal=proposal,
        original_workflow=orig_wf,
        now_utc=FIXED_NOW,
    )
    assert reuse.status == "BLOCKED"
    assert reuse.failure_code == "APPROVAL_REUSED"
    assert page2.click_calls == 0


def test_direct_executor_bypass_without_approval_blocked(tmp_path: Path) -> None:
    _, pol, _, cand_wf = _setup_proposal()
    page = _FakePage()
    res = execute_workflow(cand_wf, pol, tmp_path, page_override=page)
    assert res.status == "BLOCKED"
    assert res.failure_code == "APPROVAL_REQUIRED"
    assert page.click_calls == 0


def test_deny_expired_unknown_and_mismatched_approvals_blocked(tmp_path: Path) -> None:
    orig_wf, pol, proposal, cand_wf = _setup_proposal()
    store = ApprovalStore()
    page = _FakePage()

    # 1. DENY
    deny_rec = store.issue_decision(proposal, "DENY", original_workflow=orig_wf, policy=pol, now_utc=FIXED_NOW)
    res_deny = execute_workflow(
        cand_wf, pol, tmp_path / "deny", page_override=page,
        repair_approval=deny_rec, approval_store=store, repair_proposal=proposal, original_workflow=orig_wf, now_utc=FIXED_NOW,
    )
    assert res_deny.status == "BLOCKED" and res_deny.failure_code == "APPROVAL_DENIED"

    # 2. Expired
    exp_rec = store.issue_decision(proposal, "APPROVE", original_workflow=orig_wf, policy=pol, ttl_seconds=10, now_utc=FIXED_NOW)
    res_exp = execute_workflow(
        cand_wf, pol, tmp_path / "exp", page_override=page,
        repair_approval=exp_rec, approval_store=store, repair_proposal=proposal, original_workflow=orig_wf,
        now_utc=FIXED_NOW + timedelta(seconds=60),
    )
    assert res_exp.status == "BLOCKED" and res_exp.failure_code == "APPROVAL_EXPIRED"

    # 3. Unknown / restarted store
    valid_rec = store.issue_decision(proposal, "APPROVE", original_workflow=orig_wf, policy=pol, now_utc=FIXED_NOW)
    restarted_store = ApprovalStore()
    res_restart = execute_workflow(
        cand_wf, pol, tmp_path / "restart", page_override=page,
        repair_approval=valid_rec, approval_store=restarted_store, repair_proposal=proposal, original_workflow=orig_wf, now_utc=FIXED_NOW,
    )
    assert res_restart.status == "BLOCKED" and res_restart.failure_code == "APPROVAL_MISMATCH"

    # 4. Mismatched nonce
    bad_nonce = valid_rec.model_copy(update={"nonce": "forged-nonce-1234567890123456"})
    res_nonce = execute_workflow(
        cand_wf, pol, tmp_path / "nonce", page_override=page,
        repair_approval=bad_nonce, approval_store=store, repair_proposal=proposal, original_workflow=orig_wf, now_utc=FIXED_NOW,
    )
    assert res_nonce.status == "BLOCKED" and res_nonce.failure_code == "APPROVAL_MISMATCH"

    # 5. Tampered proposal hash
    tampered_prop = proposal.model_copy(update={"score": 81})
    res_prop = execute_workflow(
        cand_wf, pol, tmp_path / "tamp", page_override=page,
        repair_approval=valid_rec, approval_store=store, repair_proposal=tampered_prop, original_workflow=orig_wf, now_utc=FIXED_NOW,
    )
    assert res_prop.status == "BLOCKED" and res_prop.failure_code == "APPROVAL_MISMATCH"

    # 6. Mismatched policy
    other_pol = RuntimePolicy(action_timeout_ms=9999)
    res_pol = execute_workflow(
        cand_wf, other_pol, tmp_path / "pol", page_override=page,
        repair_approval=valid_rec, approval_store=store, repair_proposal=proposal, original_workflow=orig_wf, now_utc=FIXED_NOW,
    )
    assert res_pol.status == "BLOCKED" and res_pol.failure_code == "APPROVAL_MISMATCH"
    assert page.click_calls == 0


def test_concurrent_consumption_allows_exactly_one_success() -> None:
    orig_wf, pol, proposal, cand_wf = _setup_proposal()
    store = ApprovalStore()
    appr = store.issue_decision(proposal, "APPROVE", original_workflow=orig_wf, policy=pol, now_utc=FIXED_NOW)

    def _attempt(_: int) -> bool:
        try:
            store.consume_for_execution(
                appr, proposal=proposal, original_workflow=orig_wf, candidate_workflow=cand_wf, policy=pol, now_utc=FIXED_NOW
            )
            return True
        except Exception:
            return False

    with ThreadPoolExecutor(max_workers=8) as pool:
        outcomes = list(pool.map(_attempt, range(8)))
    assert outcomes.count(True) == 1
    assert outcomes.count(False) == 7


def test_failed_repaired_execution_does_not_restore_approval(tmp_path: Path) -> None:
    orig_wf, pol, proposal, cand_wf = _setup_proposal()
    store = ApprovalStore()
    appr = store.issue_decision(proposal, "APPROVE", original_workflow=orig_wf, policy=pol, now_utc=FIXED_NOW)
    failing_page = _FakePage(raise_on_click=RuntimeError("DOM vanished"))

    failed_res = execute_workflow(
        cand_wf, pol, tmp_path / "fail1", page_override=failing_page,
        repair_approval=appr, approval_store=store, repair_proposal=proposal, original_workflow=orig_wf, now_utc=FIXED_NOW,
    )
    assert failed_res.status == "OUTCOME_UNKNOWN"

    # Retry with same approval must be blocked
    retry_page = _FakePage()
    retry_res = execute_workflow(
        cand_wf, pol, tmp_path / "fail2", page_override=retry_page,
        repair_approval=appr, approval_store=store, repair_proposal=proposal, original_workflow=orig_wf, now_utc=FIXED_NOW,
    )
    assert retry_res.status == "BLOCKED"
    assert retry_res.failure_code == "APPROVAL_REUSED"
    assert retry_page.click_calls == 0
