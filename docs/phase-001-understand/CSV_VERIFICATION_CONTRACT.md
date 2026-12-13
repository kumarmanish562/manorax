# MNR-003.07 — CSV Verification Contract

**Status: PROPOSED CONTRACT — NO MODEL, PARSER OR RESULT SCHEMA IMPLEMENTED.** Contract drafts below require reconciliation with actual executor output and independently approved fixture/oracle before implementation.

## Trusted policy inputs

The verifier must receive independently trusted execution evidence and a verifier-selected policy resolved from a fixed local registry. Policy selection may use a fixture/report ID, but must not accept arbitrary filesystem paths from a downloaded artifact or workflow. The policy describes exact allowed filename/identity, encoding, delimiter, headers/order, key, row count, period/category, expected record reference, numeric syntax/scale, aggregate rules, size/record/field limits and row-order semantics.

Candidate W-01 policy (unverified proposal): `csv`, UTF-8/UTF-8 BOM, comma delimiter, exact five headers `report_id,period,category,region,amount`, key `report_id`, exact 3 rows, 2026-11 sales, exact expected records above, integer amount values, total `37900`, order-insensitive keyed comparison. The expected records reside only in the proposal; no trusted CSV oracle file currently exists.

## Provenance contract

Require trusted execution result with matching run ID, workflow ID/version/content hash, artifact ID and `ACTIONS_COMPLETED` status; for download, require completed status, approved artifact relative path under the run root, recorded size and SHA-256 (or accepted integrity algorithm), plus any required repair proposal/hash/approval binding. Reject missing or inconsistent metadata as `ARTIFACT_RUN_MISMATCH` or `VERIFICATION_BLOCKED` according to the failure stage.

Resolve canonical paths under the authorized run directory and ensure containment. Reject absolute, traversal, alternate-stream, symlink/reparse-point escape or unexpected path forms. A trusted-run recorded hash is compared to a recomputed hash; hash equality is integrity evidence only, not correctness proof. A filename/mtime alone does not prove freshness.

## Parsing and comparison rules

- Check file size before reading; limits for file bytes, rows, columns and fields must be fixed in configuration and tested.
- Decode only allowed encoding; candidate UTF-8 with optional BOM. Reject invalid bytes; do not guess encodings.
- Use strict CSV quoting/record parsing. Fix comma delimiter and quote behavior per fixture policy. Reject malformed quoting, NULs, empty file, duplicate headers, missing/extra columns, wrong header order when exact order is required, inconsistent row widths and forbidden blank records.
- Validate `report_id`, `period`, `category`, and other text fields exactly against trusted expected rows; do not silently trim, case-fold or normalize.
- Detect duplicate primary keys before constructing key maps. Then report missing, unexpected and changed records/columns individually. No record overwrites.
- Apply report identity checks independently of filename: expected report ID/fixture, period and category must match.
- Parse numeric values only after strict lexical validation using `Decimal`; reject non-finite values, unsupported signs/scales/exponents, whitespace, malformed strings and overflow. Never round to pass.
- Validate exact row count, every expected record, and configured aggregate totals. A matching total cannot excuse wrong records.
- If `require_record_order` is true, compare exact order. If false, key-based comparison is exact and duplicate keys still fail.

## Result object proposal

Illustrative shape only; it is not an actual result:

```json
{
  "schema_version": "0.1.0",
  "verification_id": "synthetic-verification-id",
  "run_id": "synthetic-run-id",
  "workflow_id": "w01-report-download",
  "workflow_version": 1,
  "artifact_id": "report",
  "artifact_sha256": "illustrative-hash-not-computed",
  "fixture_id": "sales-2026-11",
  "execution_status": "ACTIONS_COMPLETED",
  "verification_status": "VERIFICATION_PENDING",
  "checks": [],
  "expected": { "row_count": 3, "amount_total": "37900" },
  "actual": null,
  "mismatches": [],
  "failure": null
}
```

On completion, `checks` contains bounded named check/status entries; actual aggregate/count values can be recorded when safe; mismatches identify record key and field without exposing unnecessary values. `VERIFIED` is valid only if every required check passed. Unexpected exception -> `VERIFICATION_ERROR`; missing oracle/evidence -> `VERIFICATION_BLOCKED`; any correctness/provenance mismatch -> `VERIFICATION_FAILED`. Never report `VERIFIED` with missing checks, missing evidence or untrusted expected data.

## Failure code vocabulary (proposed)

`ARTIFACT_NOT_FOUND`, `ARTIFACT_RUN_MISMATCH`, `ARTIFACT_INTEGRITY_MISMATCH`, `ARTIFACT_PATH_INVALID`, `DOWNLOAD_INCOMPLETE`, `FILE_SIZE_EXCEEDED`, `CSV_ENCODING_INVALID`, `CSV_PARSE_FAILED`, `HEADER_MISMATCH`, `ROW_COUNT_MISMATCH`, `REPORT_IDENTITY_MISMATCH`, `DUPLICATE_RECORD_KEY`, `MISSING_RECORD`, `UNEXPECTED_RECORD`, `FIELD_VALUE_MISMATCH`, `NUMERIC_VALUE_INVALID`, `AGGREGATE_MISMATCH`, `ORACLE_UNAVAILABLE`, and `VERIFIER_ERROR`. Reconcile naming with actual executor result conventions before code; preserve underlying failure stages and do not collapse all errors into one code.

## Integration boundary

Normal and approved repaired run results can request verification only when they reference the exact artifact and policy. A repaired run must also bind to the approved repair proposal and repaired workflow hash; original expected outcomes remain unchanged. `VERIFIED` does not itself persist/accept a revision. MNR-003.07 does not edit the artifact or oracle. Full permanent revision acceptance is a later separately authorized control.
