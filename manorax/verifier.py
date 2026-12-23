"""Independent CSV business outcome verifier for MANORAX P-EXP-008 and P-EXP-010."""

from __future__ import annotations

import csv
import hashlib
import io
import os
import re
import stat
import uuid
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.executor import DEFAULT_RUN_REGISTRY, TrustedRunRegistry, compute_policy_hash
from manorax.generator import compute_workflow_hash
from manorax.repair_schemas import ApprovalRecord, RepairProposal
from manorax.schemas import Workflow
from manorax.verification_schemas import (
    W01_OUTCOME_SPEC,
    OutcomeSpecification,
    VerificationCheck,
    VerificationFailureCode,
    VerificationResult,
    VerificationStatus,
)

MAX_ARTIFACT_BYTES = 1_048_576
MAX_CSV_ROWS = 100
MAX_CSV_COLS = 10
MAX_FIELD_LEN = 256
STRICT_DECIMAL_RE = re.compile(r"^[0-9]{1,12}(\.[0-9]{1,2})?$")
WINDOWS_RESERVED_NAMES = frozenset(
    {
        "CON", "PRN", "AUX", "NUL",
        "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
        "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
    }
)

ALL_CHECK_IDS: tuple[str, ...] = (
    "execution_eligibility",
    "workflow_provenance",
    "policy_provenance",
    "artifact_identity",
    "artifact_path_safety",
    "artifact_freshness",
    "artifact_size",
    "artifact_sha256",
    "encoding",
    "csv_syntax",
    "header_order",
    "row_count",
    "record_key_uniqueness",
    "expected_record_keys",
    "expected_period",
    "expected_category",
    "expected_regions",
    "individual_amount_values",
    "aggregate_amount_total",
)


def _build_checks(
    statuses: dict[str, tuple[str, str | None]],
) -> list[VerificationCheck]:
    checks: list[VerificationCheck] = []
    for cid in ALL_CHECK_IDS:
        st, detail = statuses.get(cid, ("SKIPPED", None))
        checks.append(VerificationCheck(check_id=cid, status=st, detail=detail))  # type: ignore[arg-type]
    return checks


def _validate_safe_relative_csv_path(relative_path: str, run_dir: Path) -> tuple[Path | None, str | None]:
    if not relative_path or len(relative_path) > 128:
        return None, "Empty or overlong artifact path."
    if os.path.isabs(relative_path) or "/" in relative_path or "\\" in relative_path or ":" in relative_path:
        return None, f"Unsafe or non-flat artifact path: {relative_path}"
    if relative_path in {".", ".."} or ".." in relative_path:
        return None, f"Path traversal rejected: {relative_path}"
    stem = Path(relative_path).stem.upper()
    if stem in WINDOWS_RESERVED_NAMES:
        return None, f"Windows reserved device name rejected: {relative_path}"
    if Path(relative_path).suffix.lower() != ".csv":
        return None, f"Unauthorized file extension: {relative_path}"

    resolved_dir = run_dir.resolve()
    candidate = resolved_dir / relative_path
    try:
        lstat_res = os.lstat(candidate)
    except OSError as exc:
        return None, f"Artifact cannot be stat'd: {type(exc).__name__}"

    if stat.S_ISLNK(lstat_res.st_mode) or candidate.is_symlink():
        return None, "Symlink artifact rejected."
    file_attrs = getattr(lstat_res, "st_file_attributes", 0)
    if file_attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400):
        return None, "Reparse point artifact rejected."
    if not stat.S_ISREG(lstat_res.st_mode):
        return None, "Non-regular artifact file rejected."

    resolved_file = candidate.resolve()
    if resolved_file.parent != resolved_dir:
        return None, "Artifact escaped trusted run directory."
    return resolved_file, None


def verify_run_outcome(
    run_result: RunResult,
    *,
    workflow: Workflow,
    policy: RuntimePolicy,
    run_dir: Path,
    outcome_spec: OutcomeSpecification = W01_OUTCOME_SPEC,
    run_registry: TrustedRunRegistry | None = DEFAULT_RUN_REGISTRY,
    repair_proposal: RepairProposal | None = None,
    repair_approval: ApprovalRecord | None = None,
    verification_id: str | None = None,
    now_utc: datetime | None = None,
) -> VerificationResult:
    """Independently verify downloaded CSV bytes against the trusted W-01 outcome specification."""
    actual_ver_id = verification_id or f"ver-{uuid.uuid4().hex[:12]}"
    spec_hash = outcome_spec.canonical_hash()
    verified_ts = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    wf_hash = compute_workflow_hash(workflow)
    pol_hash = compute_policy_hash(policy)

    statuses: dict[str, tuple[str, str | None]] = {}
    observed_row_count: int | None = None
    observed_total_amount: str | None = None
    art_id: str | None = None
    art_path: str | None = None
    art_size: int | None = None
    art_sha: str | None = None

    def _finish(
        status: VerificationStatus,
        failure_code: VerificationFailureCode | None = None,
        failure_reason: str | None = None,
        promotion_eligible: bool = False,
    ) -> VerificationResult:
        return VerificationResult(
            verification_id=actual_ver_id,
            run_id=run_result.run_id,
            workflow_id=workflow.workflow_id,
            workflow_version=workflow.version,
            workflow_hash=wf_hash,
            policy_id=policy.policy_id,
            policy_hash=pol_hash,
            outcome_spec_id=outcome_spec.spec_id,
            outcome_spec_version=outcome_spec.spec_version,
            outcome_spec_hash=spec_hash,
            artifact_id=art_id,
            artifact_relative_path=art_path,
            artifact_size_bytes=art_size,
            artifact_sha256=art_sha,
            repair_proposal_id=run_result.repair_proposal_id,
            approval_id=run_result.approval_id,
            promotion_eligible=promotion_eligible,
            status=status,
            failure_code=failure_code,
            failure_reason=failure_reason,
            expected_row_count=outcome_spec.expected_row_count,
            observed_row_count=observed_row_count,
            expected_total_amount=str(outcome_spec.expected_total_amount),
            observed_total_amount=observed_total_amount,
            checks=_build_checks(statuses),
            verified_at=verified_ts,
        )

    # 1. Trusted execution registry & execution eligibility
    if run_registry is None:
        statuses["execution_eligibility"] = ("FAILED", "Trusted run registry is required.")
        return _finish("BLOCKED", "PROVENANCE_UNTRUSTED", "Trusted run registry unavailable.")

    reg_entry = run_registry.get(run_result.run_id)
    if reg_entry is None or reg_entry[0] != run_result:
        statuses["execution_eligibility"] = ("FAILED", "RunResult not found or tampered in trusted run registry.")
        return _finish("BLOCKED", "PROVENANCE_UNTRUSTED", "Untrusted or forged RunResult.")

    registered_run_dir = reg_entry[1]
    if run_result.status != "ACTIONS_COMPLETED" or len(run_result.steps) != 4 or any(s.status != "passed" for s in run_result.steps):
        statuses["execution_eligibility"] = ("FAILED", f"Execution status is {run_result.status}.")
        return _finish("BLOCKED", "EXECUTION_NOT_COMPLETED", f"Cannot verify run with status {run_result.status}.")
    statuses["execution_eligibility"] = ("PASSED", "Trusted ACTIONS_COMPLETED run confirmed.")

    # 2. Workflow provenance & repair provenance
    if run_result.workflow_id != workflow.workflow_id or run_result.workflow_version != workflow.version or run_result.workflow_hash != wf_hash:
        statuses["workflow_provenance"] = ("FAILED", "Workflow identity or hash mismatch.")
        return _finish("BLOCKED", "WORKFLOW_PROVENANCE_MISMATCH", "RunResult workflow hash mismatch.")

    if workflow.version > 1:
        if (
            repair_proposal is None
            or repair_approval is None
            or run_result.repair_proposal_id != repair_proposal.proposal_id
            or run_result.approval_id != repair_approval.approval_id
            or repair_proposal.candidate_workflow_hash != wf_hash
        ):
            statuses["workflow_provenance"] = ("FAILED", "Missing or mismatched repair proposal/approval provenance.")
            return _finish("BLOCKED", "REPAIR_PROVENANCE_MISMATCH", "Repaired workflow lacks matching proposal/approval provenance.")
    statuses["workflow_provenance"] = ("PASSED", "Workflow and repair provenance verified.")

    # 3. Policy provenance
    if run_result.policy_id != policy.policy_id or run_result.policy_hash != pol_hash:
        statuses["policy_provenance"] = ("FAILED", "Policy identity or hash mismatch.")
        return _finish("BLOCKED", "POLICY_PROVENANCE_MISMATCH", "RunResult policy hash mismatch.")
    statuses["policy_provenance"] = ("PASSED", "Policy provenance verified.")

    # 4. Artifact selection & identity
    if len(run_result.artifacts) == 0:
        statuses["artifact_identity"] = ("FAILED", "No artifact recorded in RunResult.")
        return _finish("BLOCKED", "ARTIFACT_NOT_FOUND", "RunResult contains no artifacts.")
    if len(run_result.artifacts) > 1:
        statuses["artifact_identity"] = ("FAILED", "Multiple artifacts recorded; selection ambiguous.")
        return _finish("BLOCKED", "ARTIFACT_AMBIGUOUS", "Multiple artifacts recorded in RunResult.")

    artifact = run_result.artifacts[0]
    art_id = artifact.artifact_id
    art_path = artifact.relative_path
    art_size = artifact.size_bytes
    art_sha = artifact.sha256

    if artifact.artifact_id != "report" or artifact.relative_path != outcome_spec.expected_filename:
        statuses["artifact_identity"] = ("FAILED", f"Unexpected artifact {artifact.artifact_id}/{artifact.relative_path}.")
        return _finish("BLOCKED", "ARTIFACT_RUN_MISMATCH", "Artifact identity or filename does not match W-01 contract.")
    statuses["artifact_identity"] = ("PASSED", f"Artifact {art_id} ({art_path}) matched.")

    # 5. Safe path resolution
    safe_path, path_err = _validate_safe_relative_csv_path(artifact.relative_path, run_dir)
    if safe_path is None:
        statuses["artifact_path_safety"] = ("FAILED", path_err)
        return _finish("BLOCKED", "ARTIFACT_PATH_INVALID", path_err)
    statuses["artifact_path_safety"] = ("PASSED", "Contained regular CSV path verified.")

    # 6. Freshness / run-directory isolation
    if run_dir.resolve() != registered_run_dir:
        statuses["artifact_freshness"] = ("FAILED", "Supplied run_dir does not match registered execution directory.")
        return _finish("BLOCKED", "ARTIFACT_RUN_MISMATCH", "Cross-run or stale run directory rejected.")
    statuses["artifact_freshness"] = ("PASSED", "Artifact directory matches registered run.")

    # 7 & 8. Single bounded read -> size & SHA-256 on exact same bytes
    try:
        with open(safe_path, "rb") as fh:
            raw_bytes = fh.read(MAX_ARTIFACT_BYTES + 1)
    except OSError as exc:
        statuses["artifact_size"] = ("FAILED", f"Failed to read artifact: {type(exc).__name__}")
        return _finish("NOT_VERIFIED", "ARTIFACT_NOT_FOUND", "Artifact could not be read.")

    if len(raw_bytes) > MAX_ARTIFACT_BYTES:
        statuses["artifact_size"] = ("FAILED", f"Artifact exceeds {MAX_ARTIFACT_BYTES} bytes.")
        return _finish("NOT_VERIFIED", "FILE_SIZE_EXCEEDED", "Artifact exceeded maximum allowed byte size.")
    if len(raw_bytes) != artifact.size_bytes:
        statuses["artifact_size"] = ("FAILED", f"Expected {artifact.size_bytes} bytes, read {len(raw_bytes)} bytes.")
        return _finish("NOT_VERIFIED", "ARTIFACT_INTEGRITY_MISMATCH", "Artifact byte size mismatch (truncated or tampered).")
    statuses["artifact_size"] = ("PASSED", f"Exact byte size {len(raw_bytes)} verified.")

    actual_sha = hashlib.sha256(raw_bytes).hexdigest()
    if actual_sha != artifact.sha256:
        statuses["artifact_sha256"] = ("FAILED", "SHA-256 digest mismatch.")
        return _finish("NOT_VERIFIED", "ARTIFACT_INTEGRITY_MISMATCH", "Artifact SHA-256 does not match RunResult.")
    statuses["artifact_sha256"] = ("PASSED", "SHA-256 integrity verified.")

    # 9. Encoding (UTF-8 / optional UTF-8 BOM, reject NULs)
    if b"\x00" in raw_bytes:
        statuses["encoding"] = ("FAILED", "NUL byte detected in CSV.")
        return _finish("NOT_VERIFIED", "CSV_PARSE_FAILED", "NUL byte detected in CSV.")
    try:
        text = raw_bytes.decode("utf-8-sig", errors="strict")
    except UnicodeDecodeError:
        statuses["encoding"] = ("FAILED", "Invalid UTF-8 byte sequence.")
        return _finish("NOT_VERIFIED", "CSV_ENCODING_INVALID", "Invalid UTF-8 encoding.")
    statuses["encoding"] = ("PASSED", "Strict UTF-8/BOM decoding succeeded.")

    # 10. CSV syntax
    if not text.strip():
        statuses["csv_syntax"] = ("FAILED", "Empty CSV file.")
        return _finish("NOT_VERIFIED", "CSV_PARSE_FAILED", "CSV file is empty.")

    try:
        reader = csv.reader(io.StringIO(text, newline=""), delimiter=",", quotechar='"', strict=True)
        rows: list[list[str]] = []
        for row in reader:
            if len(rows) >= MAX_CSV_ROWS:
                statuses["csv_syntax"] = ("FAILED", f"CSV exceeds max rows ({MAX_CSV_ROWS}).")
                return _finish("NOT_VERIFIED", "FILE_SIZE_EXCEEDED", "CSV row count limit exceeded.")
            if len(row) > MAX_CSV_COLS:
                statuses["csv_syntax"] = ("FAILED", f"Row exceeds max columns ({MAX_CSV_COLS}).")
                return _finish("NOT_VERIFIED", "CSV_PARSE_FAILED", "CSV column count limit exceeded.")
            if len(row) == 0:
                statuses["csv_syntax"] = ("FAILED", "Blank CSV row rejected.")
                return _finish("NOT_VERIFIED", "CSV_PARSE_FAILED", "Blank CSV row rejected.")
            if any(len(field) > MAX_FIELD_LEN for field in row):
                statuses["csv_syntax"] = ("FAILED", f"Field exceeds max length ({MAX_FIELD_LEN}).")
                return _finish("NOT_VERIFIED", "CSV_PARSE_FAILED", "CSV field length limit exceeded.")
            rows.append(row)
    except csv.Error as exc:
        statuses["csv_syntax"] = ("FAILED", f"Malformed CSV syntax: {exc}")
        return _finish("NOT_VERIFIED", "CSV_PARSE_FAILED", "Malformed CSV quoting or syntax.")

    if len({len(row) for row in rows}) != 1:
        statuses["csv_syntax"] = ("FAILED", "Inconsistent CSV column width.")
        return _finish("NOT_VERIFIED", "CSV_PARSE_FAILED", "Inconsistent column width in CSV.")
    statuses["csv_syntax"] = ("PASSED", f"Parsed {len(rows)} rows strictly.")

    # 11. Header order
    header_row = tuple(rows[0])
    if len(set(header_row)) != len(header_row) or header_row != outcome_spec.expected_headers:
        statuses["header_order"] = ("FAILED", f"Observed headers {list(header_row)}.")
        return _finish("NOT_VERIFIED", "HEADER_MISMATCH", f"Expected headers {list(outcome_spec.expected_headers)}.")
    statuses["header_order"] = ("PASSED", "Exact header order verified.")

    # 12. Row count
    data_rows = rows[1:]
    observed_row_count = len(data_rows)
    if observed_row_count != outcome_spec.expected_row_count:
        statuses["row_count"] = ("FAILED", f"Expected {outcome_spec.expected_row_count} rows, observed {observed_row_count}.")
        return _finish("NOT_VERIFIED", "ROW_COUNT_MISMATCH", f"Expected {outcome_spec.expected_row_count} data rows, got {observed_row_count}.")
    statuses["row_count"] = ("PASSED", f"Exact data row count {observed_row_count} verified.")

    # 13. Record-key uniqueness & 14. Expected record keys
    expected_map = {rec.report_id: rec for rec in outcome_spec.expected_records}
    observed_map: dict[str, list[str]] = {}
    for row in data_rows:
        key = row[0]
        if key in observed_map:
            statuses["record_key_uniqueness"] = ("FAILED", f"Duplicate report_id: {key}")
            return _finish("NOT_VERIFIED", "DUPLICATE_RECORD_KEY", f"Duplicate report_id {key}.")
        observed_map[key] = row
    statuses["record_key_uniqueness"] = ("PASSED", "All record keys unique.")

    missing_keys = sorted(set(expected_map.keys()) - set(observed_map.keys()))
    extra_keys = sorted(set(observed_map.keys()) - set(expected_map.keys()))
    if missing_keys:
        statuses["expected_record_keys"] = ("FAILED", f"Missing record keys: {missing_keys}")
        return _finish("NOT_VERIFIED", "MISSING_RECORD", f"Missing expected records: {missing_keys}")
    if extra_keys:
        statuses["expected_record_keys"] = ("FAILED", f"Unexpected record keys: {extra_keys}")
        return _finish("NOT_VERIFIED", "UNEXPECTED_RECORD", f"Unexpected records: {extra_keys}")
    statuses["expected_record_keys"] = ("PASSED", "Exact expected record keys matched.")

    # 15-18. Period, Category, Regions, Individual Decimal amounts
    parsed_amounts: dict[str, Decimal] = {}
    for key, exp in expected_map.items():
        row = observed_map[key]
        _, period_val, category_val, region_val, amount_str = row

        if period_val != exp.period:
            statuses["expected_period"] = ("FAILED", f"Row {key} period={period_val!r}, expected {exp.period!r}.")
            return _finish("NOT_VERIFIED", "REPORT_IDENTITY_MISMATCH", f"Period mismatch on {key}.")

        if category_val != exp.category:
            statuses["expected_category"] = ("FAILED", f"Row {key} category={category_val!r}, expected {exp.category!r}.")
            return _finish("NOT_VERIFIED", "REPORT_IDENTITY_MISMATCH", f"Category mismatch on {key}.")

        if region_val != exp.region:
            statuses["expected_regions"] = ("FAILED", f"Row {key} region={region_val!r}, expected {exp.region!r}.")
            return _finish("NOT_VERIFIED", "FIELD_VALUE_MISMATCH", f"Region mismatch on {key}.")

        if not STRICT_DECIMAL_RE.match(amount_str):
            statuses["individual_amount_values"] = ("FAILED", f"Invalid Decimal format on {key}: {amount_str!r}")
            return _finish("NOT_VERIFIED", "NUMERIC_VALUE_INVALID", f"Invalid numeric amount format on {key}.")
        try:
            amt = Decimal(amount_str)
        except InvalidOperation:
            statuses["individual_amount_values"] = ("FAILED", f"Decimal parse error on {key}.")
            return _finish("NOT_VERIFIED", "NUMERIC_VALUE_INVALID", f"Decimal parse error on {key}.")
        if not amt.is_finite() or amt != exp.amount:
            statuses["individual_amount_values"] = ("FAILED", f"Amount mismatch on {key}: {amt} != {exp.amount}")
            return _finish("NOT_VERIFIED", "FIELD_VALUE_MISMATCH", f"Amount mismatch on {key}.")
        parsed_amounts[key] = amt

    statuses["expected_period"] = ("PASSED", f"All rows match period {outcome_spec.expected_period}.")
    statuses["expected_category"] = ("PASSED", f"All rows match category {outcome_spec.expected_category}.")
    statuses["expected_regions"] = ("PASSED", "All row regions match expected oracle.")
    statuses["individual_amount_values"] = ("PASSED", "All individual Decimal amounts match expected oracle.")

    # 19. Aggregate total
    total = sum(parsed_amounts.values(), Decimal("0"))
    observed_total_amount = str(total)
    if total != outcome_spec.expected_total_amount:
        statuses["aggregate_amount_total"] = ("FAILED", f"Total {total} != {outcome_spec.expected_total_amount}.")
        return _finish("NOT_VERIFIED", "AGGREGATE_MISMATCH", "Aggregate Decimal total mismatch.")
    statuses["aggregate_amount_total"] = ("PASSED", f"Exact Decimal total {total} verified.")

    return _finish("VERIFIED", promotion_eligible=(workflow.version > 1))
