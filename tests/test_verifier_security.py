"""Artifact security, path safety, freshness, and provenance tests (P-EXP-008 & P-EXP-010)."""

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
from manorax.verifier import verify_run_outcome

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"
FIXED_NOW = datetime(2026, 12, 22, 20, 40, 0, tzinfo=timezone.utc)

VALID_CSV_BYTES = (
    "report_id,period,category,region,amount\n"
    "RPT-001,2026-11,sales,North,12500\n"
    "RPT-002,2026-11,sales,South,9800\n"
    "RPT-003,2026-11,sales,West,15600\n"
).encode("utf-8")


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _make_run(
    tmp_path: Path,
    run_id: str,
    *,
    status: str = "ACTIONS_COMPLETED",
    artifacts: list[ArtifactRef] | None = None,
    write_file_bytes: bytes | None = VALID_CSV_BYTES,
    filename: str = "sales-2026-11.csv",
) -> tuple[Workflow, RuntimePolicy, RunResult, TrustedRunRegistry, Path]:
    wf = _load_workflow()
    pol = RuntimePolicy()
    run_dir = tmp_path / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    if write_file_bytes is not None:
        (run_dir / filename).write_bytes(write_file_bytes)

    if artifacts is None:
        artifacts = [
            ArtifactRef(
                artifact_id="report",
                relative_path=filename,
                size_bytes=len(VALID_CSV_BYTES),
                sha256=hashlib.sha256(VALID_CSV_BYTES).hexdigest(),
            )
        ]

    run_res = RunResult(
        run_id=run_id,
        workflow_id=wf.workflow_id,
        workflow_version=wf.version,
        workflow_hash=compute_workflow_hash(wf),
        policy_id=pol.policy_id,
        policy_hash=compute_policy_hash(pol),
        status=status,  # type: ignore[arg-type]
        steps=[
            StepResult(step_id="step-1", action="navigate", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[0].source_events)),
            StepResult(step_id="step-2", action="select_option", locator="#report-period", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[1].source_events)),
            StepResult(step_id="step-3", action="select_option", locator="#report-type", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[2].source_events)),
            StepResult(step_id="step-4", action="download", locator="#export-csv", status="passed", dispatch_state="completed", source_events=copy.deepcopy(wf.steps[3].source_events)),
        ],
        artifacts=artifacts,
    )
    reg = TrustedRunRegistry()
    reg.register(run_res, run_dir)
    return wf, pol, run_res, reg, run_dir


@pytest.mark.parametrize("bad_status", ["FAILED", "BLOCKED", "OUTCOME_UNKNOWN"])
def test_non_completed_execution_blocked(tmp_path: Path, bad_status: str) -> None:
    wf, pol, run_res, reg, run_dir = _make_run(tmp_path, f"run-{bad_status}", status=bad_status)
    res = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=run_dir, run_registry=reg, now_utc=FIXED_NOW)
    assert res.status == "BLOCKED"
    assert res.failure_code == "EXECUTION_NOT_COMPLETED"


def test_forged_unregistered_run_result_blocked(tmp_path: Path) -> None:
    wf, pol, run_res, _, run_dir = _make_run(tmp_path, "run-forged")
    empty_reg = TrustedRunRegistry()
    res = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=run_dir, run_registry=empty_reg, now_utc=FIXED_NOW)
    assert res.status == "BLOCKED"
    assert res.failure_code == "PROVENANCE_UNTRUSTED"


def test_workflow_and_policy_provenance_mismatch_blocked(tmp_path: Path) -> None:
    wf, pol, run_res, reg, run_dir = _make_run(tmp_path, "run-prov")
    other_wf = wf.model_copy(update={"source_session_id": "other-session-01"})
    res_wf = verify_run_outcome(run_res, workflow=other_wf, policy=pol, run_dir=run_dir, run_registry=reg, now_utc=FIXED_NOW)
    assert res_wf.status == "BLOCKED"
    assert res_wf.failure_code == "WORKFLOW_PROVENANCE_MISMATCH"

    other_pol = RuntimePolicy(action_timeout_ms=9999)
    res_pol = verify_run_outcome(run_res, workflow=wf, policy=other_pol, run_dir=run_dir, run_registry=reg, now_utc=FIXED_NOW)
    assert res_pol.status == "BLOCKED"
    assert res_pol.failure_code == "POLICY_PROVENANCE_MISMATCH"


def test_artifact_selection_errors_blocked(tmp_path: Path) -> None:
    wf, pol, run_res, reg, run_dir = _make_run(tmp_path, "run-missing", artifacts=[])
    res_missing = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=run_dir, run_registry=reg, now_utc=FIXED_NOW)
    assert res_missing.status == "BLOCKED" and res_missing.failure_code == "ARTIFACT_NOT_FOUND"

    dup_art = ArtifactRef(artifact_id="report", relative_path="sales-2026-11.csv", size_bytes=len(VALID_CSV_BYTES), sha256=hashlib.sha256(VALID_CSV_BYTES).hexdigest())
    wf2, pol2, run_res2, reg2, run_dir2 = _make_run(tmp_path, "run-dup", artifacts=[dup_art, dup_art])
    res_dup = verify_run_outcome(run_res2, workflow=wf2, policy=pol2, run_dir=run_dir2, run_registry=reg2, now_utc=FIXED_NOW)
    assert res_dup.status == "BLOCKED" and res_dup.failure_code == "ARTIFACT_AMBIGUOUS"

    wrong_name = ArtifactRef(artifact_id="report", relative_path="other.csv", size_bytes=len(VALID_CSV_BYTES), sha256=hashlib.sha256(VALID_CSV_BYTES).hexdigest())
    wf3, pol3, run_res3, reg3, run_dir3 = _make_run(tmp_path, "run-name", artifacts=[wrong_name])
    res_name = verify_run_outcome(run_res3, workflow=wf3, policy=pol3, run_dir=run_dir3, run_registry=reg3, now_utc=FIXED_NOW)
    assert res_name.status == "BLOCKED" and res_name.failure_code == "ARTIFACT_RUN_MISMATCH"


@pytest.mark.parametrize(
    "unsafe_path",
    [
        "C:\\temp\\sales-2026-11.csv",
        "../sales-2026-11.csv",
        "sub/sales-2026-11.csv",
        "sales-2026-11.csv:stream",
        "CON.csv",
    ],
)
def test_unsafe_artifact_paths_blocked(tmp_path: Path, unsafe_path: str) -> None:
    from manorax.verifier import _validate_safe_relative_csv_path

    safe, err = _validate_safe_relative_csv_path(unsafe_path, tmp_path)
    assert safe is None
    assert err is not None


def test_non_regular_file_and_stale_run_dir_blocked(tmp_path: Path) -> None:
    # Non-regular file (directory named sales-2026-11.csv)
    wf, pol, run_res, reg, run_dir = _make_run(tmp_path, "run-dir-as-file", write_file_bytes=None)
    (run_dir / "sales-2026-11.csv").mkdir()
    res_dir = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=run_dir, run_registry=reg, now_utc=FIXED_NOW)
    assert res_dir.status == "BLOCKED" and res_dir.failure_code == "ARTIFACT_PATH_INVALID"

    # Stale / cross-run directory substitution
    wf2, pol2, run_res2, reg2, _ = _make_run(tmp_path, "run-fresh")
    stale_dir = tmp_path / "run-stale-other"
    stale_dir.mkdir()
    (stale_dir / "sales-2026-11.csv").write_bytes(VALID_CSV_BYTES)
    res_stale = verify_run_outcome(run_res2, workflow=wf2, policy=pol2, run_dir=stale_dir, run_registry=reg2, now_utc=FIXED_NOW)
    assert res_stale.status == "BLOCKED" and res_stale.failure_code == "ARTIFACT_RUN_MISMATCH"


def test_tampered_and_truncated_artifact_rejected(tmp_path: Path) -> None:
    # Truncated (size mismatch)
    wf, pol, run_res, reg, run_dir = _make_run(tmp_path, "run-trunc")
    (run_dir / "sales-2026-11.csv").write_bytes(VALID_CSV_BYTES[:20])
    res_trunc = verify_run_outcome(run_res, workflow=wf, policy=pol, run_dir=run_dir, run_registry=reg, now_utc=FIXED_NOW)
    assert res_trunc.status == "NOT_VERIFIED" and res_trunc.failure_code == "ARTIFACT_INTEGRITY_MISMATCH"

    # Same size, different byte (SHA-256 mismatch)
    wf2, pol2, run_res2, reg2, run_dir2 = _make_run(tmp_path, "run-tamper")
    tampered = VALID_CSV_BYTES.replace(b"12500", b"12501")
    assert len(tampered) == len(VALID_CSV_BYTES)
    (run_dir2 / "sales-2026-11.csv").write_bytes(tampered)
    res_tamper = verify_run_outcome(run_res2, workflow=wf2, policy=pol2, run_dir=run_dir2, run_registry=reg2, now_utc=FIXED_NOW)
    assert res_tamper.status == "NOT_VERIFIED" and res_tamper.failure_code == "ARTIFACT_INTEGRITY_MISMATCH"
