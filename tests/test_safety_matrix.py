"""Consolidated P-EXP-009 safety matrix gap-closure tests (NTV-001..NTV-070)."""

from __future__ import annotations

import copy
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError

from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.generator import compute_workflow_hash
from manorax.repair import evaluate_and_propose_repair
from manorax.repair_schemas import CandidateObservation
from manorax.revision_service import promote_verified_candidate
from manorax.schemas import Workflow
from manorax.store import ManoraxStore, PersistenceError
from manorax.verification_schemas import ExpectedReportRecord, OutcomeSpecification
from manorax.verifier import _validate_safe_relative_csv_path, verify_run_outcome
from tests.test_approval import FIXED_NOW as APPROVAL_FIXED_NOW, _FakePage, _setup_proposal

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
FIXED_NOW = APPROVAL_FIXED_NOW


def _load_workflow_dict() -> dict[str, Any]:
    return json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    "unsupported_action",
    [
        "click",
        "fill",
        "wait_for",
        "assert",
        "evaluate",
        "javascript",
        "shell",
        "exec",
        "upload",
        "arbitrary_script",
        "unknown_action",
    ],
)
def test_ntv016_ntv017_unsupported_actions_rejected_at_schema_and_runtime(
    tmp_path: Path, unsupported_action: str
) -> None:
    raw = _load_workflow_dict()
    raw["steps"][3]["action"] = unsupported_action

    # 1. Schema boundary rejects
    with pytest.raises(ValidationError):
        Workflow.model_validate(raw, strict=True)

    # 2. Direct executor boundary with raw dict also rejects before browser dispatch
    with pytest.raises(ValueError):
        execute_workflow(raw, RuntimePolicy(), tmp_path)


def test_ntv020_missing_verification_config_rejected() -> None:
    raw = _load_workflow_dict()
    raw.pop("verification")
    with pytest.raises(ValidationError):
        Workflow.model_validate(raw, strict=True)


def test_ntv040_candidate_dom_mutation_after_approval_blocked(tmp_path: Path) -> None:
    orig_wf, pol, proposal, cand_wf = _setup_proposal()
    from manorax.approval import ApprovalStore

    store = ApprovalStore()
    appr = store.issue_decision(proposal, "APPROVE", original_workflow=orig_wf, policy=pol, now_utc=FIXED_NOW)

    # Candidate #download-report vanished between approval and execution
    mutated_page = _FakePage()
    mutated_page.locator = lambda sel: type("_Empty", (), {"count": lambda self: 0})()  # type: ignore[method-assign]

    res = execute_workflow(
        cand_wf,
        pol,
        tmp_path,
        page_override=mutated_page,
        repair_approval=appr,
        approval_store=store,
        repair_proposal=proposal,
        original_workflow=orig_wf,
        now_utc=FIXED_NOW,
    )
    assert res.status == "FAILED"
    assert res.failure_code == "LOCATOR_NOT_FOUND"
    assert mutated_page.click_calls == 0


def test_ntv048_ntv049_editable_approval_flag_and_wrong_run_rejected(tmp_path: Path) -> None:
    raw = _load_workflow_dict()
    raw["approved"] = True
    with pytest.raises(ValidationError):
        Workflow.model_validate(raw, strict=True)

    orig_wf, pol, proposal, cand_wf = _setup_proposal()
    from manorax.approval import ApprovalStore

    store = ApprovalStore()
    appr = store.issue_decision(proposal, "APPROVE", original_workflow=orig_wf, policy=pol, now_utc=FIXED_NOW)
    wrong_prop = proposal.model_copy(update={"failed_run_id": "run-other-999"})
    res = execute_workflow(
        cand_wf,
        pol,
        tmp_path,
        page_override=_FakePage(),
        repair_approval=appr,
        approval_store=store,
        repair_proposal=wrong_prop,
        original_workflow=orig_wf,
        now_utc=FIXED_NOW,
    )
    assert res.status == "BLOCKED"
    assert res.failure_code == "APPROVAL_MISMATCH"


def test_ntv064_symlink_artifact_rejected_if_supported(tmp_path: Path) -> None:
    real_file = tmp_path / "real.csv"
    real_file.write_text("report_id,period,category,region,amount\n", encoding="utf-8")
    link_file = tmp_path / "sales-2026-11.csv"
    try:
        os.symlink(real_file, link_file)
    except (OSError, NotImplementedError) as exc:
        pytest.skip(f"OS does not permit unprivileged symlink creation: {exc}")

    safe, err = _validate_safe_relative_csv_path("sales-2026-11.csv", tmp_path)
    assert safe is None
    assert err is not None and "Symlink" in err


def test_ntv067_ntv068_ntv070_promotion_rejects_unverified_or_substituted_oracle(tmp_path: Path) -> None:
    from tests.test_revision_service import _setup_verified_candidate

    store, orig_wf, cand_wf, pol, ver_id = _setup_verified_candidate(tmp_path)
    try:
        # NTV-070: untrusted/substituted OutcomeSpecification rejected
        fake_spec = OutcomeSpecification(
            spec_id="sales-2026-11",
            spec_version="0.1.0",
            expected_filename="sales-2026-11.csv",
            expected_headers=("report_id", "period", "category", "region", "amount"),
            expected_period="2026-11",
            expected_category="sales",
            expected_row_count=1,
            expected_total_amount=orig_wf.verification.expected_total_amount,  # type: ignore[arg-type]
            expected_records=(ExpectedReportRecord("RPT-001", "2026-11", "sales", "North", orig_wf.verification.expected_total_amount),),  # type: ignore[arg-type]
        )
        with pytest.raises(PersistenceError):
            promote_verified_candidate(
                store,
                workflow_id=orig_wf.workflow_id,
                candidate_revision_id="w01-report-download:v2",
                verification_id=ver_id,
                policy=pol,
                outcome_spec=fake_spec,
            )

        # NTV-067: missing verification_id rejected
        with pytest.raises(PersistenceError):
            promote_verified_candidate(
                store,
                workflow_id=orig_wf.workflow_id,
                candidate_revision_id="w01-report-download:v2",
                verification_id="ver-nonexistent",
                policy=pol,
            )
    finally:
        store.engine.dispose()
