"""Positive and negative CSV content verification tests (P-EXP-008 & P-EXP-010)."""

from __future__ import annotations

import copy
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from manorax.execution_schemas import ArtifactRef, RunResult, RuntimePolicy, StepResult
from manorax.executor import TrustedRunRegistry, compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.schemas import Workflow
from manorax.verifier import MAX_ARTIFACT_BYTES, verify_run_outcome

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
FIXED_NOW = datetime(2026, 12, 22, 20, 40, 0, tzinfo=timezone.utc)

VALID_CSV = (
    "report_id,period,category,region,amount\n"
    "RPT-001,2026-11,sales,North,12500\n"
    "RPT-002,2026-11,sales,South,9800\n"
    "RPT-003,2026-11,sales,West,15600\n"
)


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _register_synthetic_run(
    tmp_path: Path,
    csv_bytes: bytes,
    *,
    run_id: str = "run-ver-001",
    filename: str = "sales-2026-11.csv",
) -> tuple[Workflow, RuntimePolicy, RunResult, TrustedRunRegistry]:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_dir = tmp_path / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / filename).write_bytes(csv_bytes)

    digest = hashlib.sha256(csv_bytes).hexdigest()
    run_res = RunResult(
        run_id=run_id,
        workflow_id=wf.workflow_id,
        workflow_version=wf.version,
        workflow_hash=compute_workflow_hash(wf),
        policy_id=pol.policy_id,
        policy_hash=compute_policy_hash(pol),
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
                relative_path=filename,
                size_bytes=len(csv_bytes),
                sha256=digest,
            )
        ],
    )
    reg = TrustedRunRegistry()
    reg.register(run_res, run_dir)
    return wf, pol, run_res, reg


def test_valid_utf8_and_utf8_bom_verify_successfully(tmp_path: Path) -> None:
    for idx, payload in enumerate([VALID_CSV.encode("utf-8"), b"\xef\xbb\xbf" + VALID_CSV.encode("utf-8")]):
        wf, pol, run_res, reg = _register_synthetic_run(tmp_path, payload, run_id=f"run-ok-{idx}")
        res = verify_run_outcome(
            run_res,
            workflow=wf,
            policy=pol,
            run_dir=tmp_path / f"run-ok-{idx}",
            run_registry=reg,
            now_utc=FIXED_NOW,
        )
        assert res.status == "VERIFIED"
        assert res.failure_code is None
        assert res.observed_row_count == 3
        assert res.observed_total_amount == "37900"
        assert all(c.status == "PASSED" for c in res.checks)
        assert res.promotion_eligible is False  # v1 is original, not repaired candidate


@pytest.mark.parametrize(
    "case_name,csv_bytes,expected_code",
    [
        ("empty_file", b"", "CSV_PARSE_FAILED"),
        ("header_only", b"report_id,period,category,region,amount\n", "ROW_COUNT_MISMATCH"),
        ("missing_header", b"RPT-001,2026-11,sales,North,12500\n", "HEADER_MISMATCH"),
        ("reordered_headers", b"period,report_id,category,region,amount\n2026-11,RPT-001,sales,North,12500\n", "HEADER_MISMATCH"),
        ("duplicate_headers", b"report_id,period,category,region,region\nRPT-001,2026-11,sales,North,12500\n", "HEADER_MISMATCH"),
        ("additional_headers", b"report_id,period,category,region,amount,extra\nRPT-001,2026-11,sales,North,12500,x\n", "HEADER_MISMATCH"),
        ("invalid_utf8", b"\xff\xfe\x00\x00", "CSV_PARSE_FAILED"),
        ("invalid_utf8_no_nul", b"\x80\x81\x82", "CSV_ENCODING_INVALID"),
        ("malformed_quoting", b'report_id,period,category,region,amount\n"RPT-001,2026-11,sales,North,12500\n', "CSV_PARSE_FAILED"),
        ("missing_columns", b"report_id,period,category,region,amount\nRPT-001,2026-11,sales,North\n", "CSV_PARSE_FAILED"),
        ("additional_columns", b"report_id,period,category,region,amount\nRPT-001,2026-11,sales,North,12500,99\n", "CSV_PARSE_FAILED"),
        (
            "missing_records",
            b"report_id,period,category,region,amount\nRPT-001,2026-11,sales,North,12500\nRPT-002,2026-11,sales,South,9800\n",
            "ROW_COUNT_MISMATCH",
        ),
        (
            "additional_records",
            (
                "report_id,period,category,region,amount\n"
                "RPT-001,2026-11,sales,North,12500\n"
                "RPT-002,2026-11,sales,South,9800\n"
                "RPT-003,2026-11,sales,West,15600\n"
                "RPT-004,2026-11,sales,East,100\n"
            ).encode("utf-8"),
            "ROW_COUNT_MISMATCH",
        ),
        (
            "duplicate_record_ids",
            (
                "report_id,period,category,region,amount\n"
                "RPT-001,2026-11,sales,North,12500\n"
                "RPT-001,2026-11,sales,North,12500\n"
                "RPT-003,2026-11,sales,West,15600\n"
            ).encode("utf-8"),
            "DUPLICATE_RECORD_KEY",
        ),
        (
            "incorrect_record_id",
            (
                "report_id,period,category,region,amount\n"
                "RPT-999,2026-11,sales,North,12500\n"
                "RPT-002,2026-11,sales,South,9800\n"
                "RPT-003,2026-11,sales,West,15600\n"
            ).encode("utf-8"),
            "MISSING_RECORD",
        ),
        (
            "incorrect_period",
            (
                "report_id,period,category,region,amount\n"
                "RPT-001,2026-12,sales,North,12500\n"
                "RPT-002,2026-11,sales,South,9800\n"
                "RPT-003,2026-11,sales,West,15600\n"
            ).encode("utf-8"),
            "REPORT_IDENTITY_MISMATCH",
        ),
        (
            "incorrect_category",
            (
                "report_id,period,category,region,amount\n"
                "RPT-001,2026-11,inventory,North,12500\n"
                "RPT-002,2026-11,sales,South,9800\n"
                "RPT-003,2026-11,sales,West,15600\n"
            ).encode("utf-8"),
            "REPORT_IDENTITY_MISMATCH",
        ),
        (
            "incorrect_region",
            (
                "report_id,period,category,region,amount\n"
                "RPT-001,2026-11,sales,East,12500\n"
                "RPT-002,2026-11,sales,South,9800\n"
                "RPT-003,2026-11,sales,West,15600\n"
            ).encode("utf-8"),
            "FIELD_VALUE_MISMATCH",
        ),
        (
            "incorrect_individual_amount",
            (
                "report_id,period,category,region,amount\n"
                "RPT-001,2026-11,sales,North,12501\n"
                "RPT-002,2026-11,sales,South,9800\n"
                "RPT-003,2026-11,sales,West,15600\n"
            ).encode("utf-8"),
            "FIELD_VALUE_MISMATCH",
        ),
        (
            "decoy_correct_total_37900_wrong_records",
            (
                "report_id,period,category,region,amount\n"
                "RPT-001,2026-11,sales,North,10000\n"
                "RPT-002,2026-11,sales,South,10000\n"
                "RPT-003,2026-11,sales,West,17900\n"
            ).encode("utf-8"),
            "FIELD_VALUE_MISMATCH",
        ),
        (
            "invalid_decimal_text",
            VALID_CSV.replace("12500", "abc").encode("utf-8"),
            "NUMERIC_VALUE_INVALID",
        ),
        (
            "nan_amount",
            VALID_CSV.replace("12500", "NaN").encode("utf-8"),
            "NUMERIC_VALUE_INVALID",
        ),
        (
            "infinity_amount",
            VALID_CSV.replace("12500", "Infinity").encode("utf-8"),
            "NUMERIC_VALUE_INVALID",
        ),
        (
            "exponent_notation",
            VALID_CSV.replace("12500", "1.25e4").encode("utf-8"),
            "NUMERIC_VALUE_INVALID",
        ),
        (
            "thousands_separator",
            VALID_CSV.replace("12500", '"12,500"').encode("utf-8"),
            "NUMERIC_VALUE_INVALID",
        ),
        (
            "oversized_field",
            VALID_CSV.replace("North", "N" * 300).encode("utf-8"),
            "CSV_PARSE_FAILED",
        ),
    ],
)
def test_negative_csv_cases_rejected(
    tmp_path: Path, case_name: str, csv_bytes: bytes, expected_code: str
) -> None:
    wf, pol, run_res, reg = _register_synthetic_run(tmp_path, csv_bytes, run_id=f"run-{case_name}")
    res = verify_run_outcome(
        run_res,
        workflow=wf,
        policy=pol,
        run_dir=tmp_path / f"run-{case_name}",
        run_registry=reg,
        now_utc=FIXED_NOW,
    )
    assert res.status == "NOT_VERIFIED"
    assert res.failure_code == expected_code
    assert res.promotion_eligible is False


def test_oversized_artifact_rejected(tmp_path: Path) -> None:
    oversized = b"A" * (MAX_ARTIFACT_BYTES + 10)
    wf, pol, run_res, reg = _register_synthetic_run(tmp_path, oversized, run_id="run-oversized")
    res = verify_run_outcome(
        run_res,
        workflow=wf,
        policy=pol,
        run_dir=tmp_path / "run-oversized",
        run_registry=reg,
        now_utc=FIXED_NOW,
    )
    assert res.status == "NOT_VERIFIED"
    assert res.failure_code == "FILE_SIZE_EXCEEDED"
