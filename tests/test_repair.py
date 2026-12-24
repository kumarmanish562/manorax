"""Positive and negative tests for P-EXP-006 controlled repair discovery, gates, and scoring."""

from __future__ import annotations

import copy
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pytest

from manorax.execution_schemas import LocatorObservation, RunResult, RuntimePolicy, StepResult
from manorax.executor import compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.repair import (
    MAX_CANDIDATES,
    build_repaired_candidate_workflow,
    compute_proposal_hash,
    evaluate_and_propose_repair,
    score_candidate,
)
from manorax.repair_schemas import CandidateObservation
from manorax.schemas import Workflow

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
FIXED_NOW = datetime(2026, 12, 22, 20, 30, 0, tzinfo=timezone.utc)


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _eligible_failed_run(workflow: Workflow, policy: RuntimePolicy) -> RunResult:
    wf_hash = compute_workflow_hash(workflow)
    pol_hash = compute_policy_hash(policy)
    return RunResult(
        run_id="run-v2-fail-001",
        workflow_id=workflow.workflow_id,
        workflow_version=workflow.version,
        workflow_hash=wf_hash,
        policy_id=policy.policy_id,
        policy_hash=pol_hash,
        status="FAILED",
        failed_step_id="step-4",
        failure_code="LOCATOR_NOT_FOUND",
        steps=[
            StepResult(
                step_id="step-1",
                action="navigate",
                status="passed",
                dispatch_state="completed",
                source_events=copy.deepcopy(workflow.steps[0].source_events),
            ),
            StepResult(
                step_id="step-2",
                action="select_option",
                locator="#report-period",
                status="passed",
                dispatch_state="completed",
                source_events=copy.deepcopy(workflow.steps[1].source_events),
            ),
            StepResult(
                step_id="step-3",
                action="select_option",
                locator="#report-type",
                status="passed",
                dispatch_state="completed",
                source_events=copy.deepcopy(workflow.steps[2].source_events),
            ),
            StepResult(
                step_id="step-4",
                action="download",
                locator="#export-csv",
                status="failed",
                dispatch_state="not_dispatched",
                failure_code="LOCATOR_NOT_FOUND",
                reason="Locator #export-csv resolved to 0 elements.",
                source_events=copy.deepcopy(workflow.steps[3].source_events),
                locator_observation=LocatorObservation(
                    locator_type="css_id",
                    locator_value="#export-csv",
                    match_count=0,
                ),
            ),
        ],
        artifacts=[],
        repair_eligible=True,
    )


def _v2_obs(**overrides: Any) -> CandidateObservation:
    base = {
        "locator_type": "css_id",
        "locator_value": "#download-report",
        "tag": "button",
        "role": "button",
        "label": "Export CSV",
        "container_id": "report-center-heading",
        "match_count": 1,
        "visible": True,
        "enabled": True,
        "page_origin": "http://127.0.0.1:8765",
        "page_path": "/reports",
        "page_variant": "v1",
    }
    base.update(overrides)
    return CandidateObservation(**base)


def test_repair_scoring_rubric_determinism_and_proposal_creation() -> None:
    wf = _load_workflow()
    orig_hash = compute_workflow_hash(wf)
    pol = RuntimePolicy()
    run_res = _eligible_failed_run(wf, pol)
    obs = _v2_obs()

    r1 = evaluate_and_propose_repair(run_res, wf, pol, [obs], proposal_id="prop-001", now_utc=FIXED_NOW)
    r2 = evaluate_and_propose_repair(run_res, wf, pol, [obs], proposal_id="prop-001", now_utc=FIXED_NOW)

    assert r1.outcome == "PROPOSAL_CREATED"
    assert r1.proposal is not None
    assert r1.candidate_revision is not None
    assert r1.proposal.score == 100
    assert r1.proposal.score_breakdown.model_dump() == {
        "semantic_role_compatibility": 20,
        "intended_action_compatibility": 25,
        "approved_label_similarity": 20,
        "approved_container_context": 15,
        "locator_metadata_compatibility": 10,
        "visibility_and_enabled_state": 10,
        "total_score": 100,
    }
    assert r1.proposal.original_locator == "#export-csv"
    assert r1.proposal.proposed_locator == "#download-report"
    assert r1.proposal.proposal_hash == r2.proposal.proposal_hash
    assert compute_proposal_hash(r1.proposal) == r1.proposal.proposal_hash

    # Original workflow unchanged; candidate revision distinct
    assert compute_workflow_hash(wf) == orig_hash
    assert wf.steps[3].locator.value == "#export-csv"
    assert r1.candidate_revision.workflow.steps[3].locator.value == "#download-report"
    assert r1.candidate_revision.workflow.version == 2
    assert r1.candidate_revision.workflow.verification == wf.verification
    assert compute_workflow_hash(r1.candidate_revision.workflow) != orig_hash


def test_exact_score_threshold_boundaries_80_vs_79() -> None:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_res = _eligible_failed_run(wf, pol)

    # Exact 80: 20 + 25 + 0 ("Submit") + 15 + 10 + 10 = 80
    obs_80 = _v2_obs(label="Submit")
    res_80 = evaluate_and_propose_repair(run_res, wf, pol, [obs_80], proposal_id="prop-80", now_utc=FIXED_NOW)
    assert res_80.outcome == "PROPOSAL_CREATED"
    assert res_80.proposal is not None and res_80.proposal.score == 80

    # 75 (< 80): 20 + 25 + 10 ("Download") + 0 (wrong container) + 10 + 10 = 75
    obs_75 = _v2_obs(label="Download", container_id="other-section")
    res_75 = evaluate_and_propose_repair(run_res, wf, pol, [obs_75], proposal_id="prop-75", now_utc=FIXED_NOW)
    assert res_75.outcome == "NO_CANDIDATE"
    assert res_75.proposal is None


def test_separation_and_tie_breaking_abstain() -> None:
    wf = _load_workflow()
    # Allow a second synthetic candidate in policy to test separation math directly
    pol = RuntimePolicy(
        repair_allowed_locators={
            "#download-report": ("button", "button"),
            "#alt-export": ("button", "button"),
        }
    )
    run_res = _eligible_failed_run(wf, pol)

    # Lead of 10 (< 15): 100 vs 90 (partial label "Download" -> 10 instead of 20) -> ABSTAIN
    c1 = _v2_obs(locator_value="#download-report", label="Export CSV")  # 100
    c2 = _v2_obs(locator_value="#alt-export", label="Download")         # 90
    res_close = evaluate_and_propose_repair(run_res, wf, pol, [c1, c2], now_utc=FIXED_NOW)
    assert res_close.outcome == "AMBIGUOUS"
    assert res_close.proposal is None

    # Tied 100 vs 100 -> ABSTAIN
    c2_tie = _v2_obs(locator_value="#alt-export", label="Export CSV")
    res_tie = evaluate_and_propose_repair(run_res, wf, pol, [c1, c2_tie], now_utc=FIXED_NOW)
    assert res_tie.outcome == "AMBIGUOUS"

    # Lead of 20 (>= 15): 100 vs 80 -> ALLOWED
    c2_far = _v2_obs(locator_value="#alt-export", label="Submit")       # 80
    res_far = evaluate_and_propose_repair(run_res, wf, pol, [c1, c2_far], now_utc=FIXED_NOW)
    assert res_far.outcome == "PROPOSAL_CREATED"
    assert res_far.proposal is not None and res_far.proposal.separation_margin == 20


@pytest.mark.parametrize(
    "case_name,obs_kwargs,expected_outcome",
    [
        ("no_candidates", None, "NO_CANDIDATE"),
        ("ambiguous_match_count", {"match_count": 2}, "NO_CANDIDATE"),
        ("wrong_element_type", {"tag": "div", "role": "link"}, "NO_CANDIDATE"),
        ("hidden_candidate", {"visible": False}, "NO_CANDIDATE"),
        ("disabled_candidate", {"enabled": False}, "NO_CANDIDATE"),
        ("unauthorized_origin", {"page_origin": "https://evil.example"}, "NO_CANDIDATE"),
        ("unsupported_locator", {"locator_value": "#other-btn"}, "NO_CANDIDATE"),
    ],
)
def test_hard_safety_gates_reject_unsafe_candidates(
    case_name: str, obs_kwargs: dict[str, Any] | None, expected_outcome: str
) -> None:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_res = _eligible_failed_run(wf, pol)
    observations = [] if obs_kwargs is None else [_v2_obs(**obs_kwargs)]

    res = evaluate_and_propose_repair(run_res, wf, pol, observations, now_utc=FIXED_NOW)
    assert res.outcome == expected_outcome
    assert res.proposal is None


def test_forged_eligibility_and_uncertain_dispatch_rejected() -> None:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_res = _eligible_failed_run(wf, pol)

    # Forged repair_eligible=True on an OUTCOME_UNKNOWN run must be rejected
    forged = run_res.model_copy(
        update={
            "status": "OUTCOME_UNKNOWN",
            "failure_code": "POST_DISPATCH_UNCERTAIN",
            "repair_eligible": True,
        }
    )
    res = evaluate_and_propose_repair(forged, wf, pol, [_v2_obs()], now_utc=FIXED_NOW)
    assert res.outcome == "NOT_ELIGIBLE"
    assert res.proposal is None


def test_excessive_candidate_count_abstains() -> None:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_res = _eligible_failed_run(wf, pol)
    obs = [_v2_obs(locator_value=f"#btn-{i}") for i in range(MAX_CANDIDATES + 1)]
    res = evaluate_and_propose_repair(run_res, wf, pol, obs, now_utc=FIXED_NOW)
    assert res.outcome == "AMBIGUOUS"
    assert res.proposal is None


def test_tampered_proposal_invalidates_hash_and_multi_field_patch_blocked() -> None:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_res = _eligible_failed_run(wf, pol)
    res = evaluate_and_propose_repair(run_res, wf, pol, [_v2_obs()], proposal_id="prop-hash-01", now_utc=FIXED_NOW)
    assert res.proposal is not None

    tampered = res.proposal.model_copy(update={"score": 99})
    assert compute_proposal_hash(tampered) != res.proposal.proposal_hash

    with pytest.raises(ValueError):
        build_repaired_candidate_workflow(wf, "#evil-btn")
