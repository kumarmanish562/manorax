# MNR-003.07 — CSV Outcome Verification

**Status: CONDITIONAL VERIFICATION PREPARATION — IMPLEMENTATION BLOCKED.** This document describes a proposed deterministic CSV verifier. It is not a parser, verifier, test result, actual download, or proof of a repaired workflow. Phase 001 remains PLANNED/NO-GO under DEP-001/002.

## Objective and verification boundary

Independently decide whether a CSV artifact from a specific execution matches a trusted expected report. Separate `ACTIONS_COMPLETED` from `VERIFIED`: a successful click/download only says the executor reported an action; it does not establish report identity or correctness.

Full verification requires all configured provenance, integrity, structure, report identity, record, numeric and aggregate checks to pass. A repaired run remains `VERIFICATION_PENDING` until this verifier succeeds. A failed or blocked verification prevents revision acceptance. This task does not authorize permanent workflow persistence.

## Readiness and upstream artifacts

| Dependency | Repository evidence | Consequence |
|---|---|---|
| Phase 001 source/handover | Phase 001 PLANNED/NO-GO; DEP-001 BLOCKED, DEP-002 OPEN, DEP-004 IN_PROGRESS, DEP-013 UNVERIFIED | Executable implementation and formal phase progression blocked. |
| MNR-003.02 fixture/oracle | Proposed Markdown fixture only; no actual expected CSV files or server | No oracle can be verified against actual fixture behavior. |
| MNR-003.04 workflow contract | Conditional schema proposal only; no schema file, validator or generated workflow | No trusted accepted verification configuration exists. |
| MNR-003.05 executor | Conditional specification only; no run result or downloaded artifact manager | No actual run/artifact provenance exists. |
| MNR-003.06 controlled repair | Conditional specification only; no real approved repair or repaired run | No repair artifact or application approval can be verified. |
| Actual normal/repaired CSVs | None supplied or generated | No actual outcome verification. |

The owner task permits conditional architecture, verification contracts, rules, test cases and exact blocker recording when mandatory restrictions prevent implementation. No gate is waived.

## Verification pipeline proposal

1. Resolve a trusted expected dataset and policy by a fixed fixture identifier from separately reviewed local configuration. Never accept an arbitrary oracle path or let the artifact/run choose expected data.
2. Validate the executor result's run ID, workflow ID/revision/hash, artifact ID, action completion, completed download status, trusted relative artifact path, size bound, integrity reference, and applicable repair proposal/approval reference.
3. Resolve the artifact under the authorized run directory. Reject absolute paths, traversal, path escapes and unapproved symlink/reparse traversal. Do not trust filename or modification time alone for freshness.
4. Recompute the artifact hash and compare to the hash recorded by trusted execution evidence. A matching hash detects later change only; it does not prove the report is correct or the evidence source authentic.
5. Check byte-size limits before parsing. Decode only the configured encoding (candidate: UTF-8 with optional BOM); reject invalid encoding, unsupported delimiters, malformed quoting, empty files, NULs, over-limit row/column/field counts and inconsistent row widths.
6. Require exact approved header names/order, no duplicate/unknown columns, expected row count and report identity (period/category/fixture/report identifiers).
7. Validate primary-key uniqueness before comparison. Compare every expected record/field by key, detecting missing, extra, duplicate and changed records. Do not compare only totals.
8. Parse numeric amounts with `Decimal` under the exact configured syntax/scale. Reject non-finite, exponent, malformed, unsupported sign/scale, overflow and silent rounding unless an accepted policy explicitly defines otherwise.
9. Calculate row count and configured aggregate(s) independently from parsed records. Totals are an additional check, never a substitute for exact record equality.
10. Emit a structured, sanitized verification result with each check, status and safe mismatch references. Any required failure means `VERIFICATION_FAILED`; absent trust inputs mean `VERIFICATION_BLOCKED`; unexpected internal errors mean `VERIFICATION_ERROR`.

## Proposed W-01 oracle

The existing local demo specification supplies a synthetic November 2026 sales table. Proposed exact records are:

| report_id | period | category | region | amount |
|---|---|---|---|---:|
| RPT-001 | 2026-11 | sales | North | 12500 |
| RPT-002 | 2026-11 | sales | South | 9800 |
| RPT-003 | 2026-11 | sales | West | 15600 |

Proposed columns in exact order: `report_id, period, category, region, amount`; record count 3; key `report_id`; expected period `2026-11`; category `sales`; total `37900`; candidate filename `sales-2026-11.csv`; fixture identifier `sales-2026-11`. These are copied from the proposed MNR-003.02 source/specification; they are not implemented fixture data, independently accepted requirements or verified outputs. The oracle must be fixed independently before any future experiment and reconciled to an actual fixture. Do not generate it from the CSV under test.

For the example contract, record order is not significant; exact rows are compared by unique `report_id`. Do not normalize field strings or silently trim/case-fold values. Numeric amount syntax may be restricted to nonnegative base-10 integer strings for this W-01 oracle; another report type needs a separately approved numeric policy. The MNR task's illustrative record pair changes RPT-002 by +1000 and RPT-003 by -1000 while preserving total; exact comparison must reject this wrong report despite a matching aggregate.

## Artifact identity and result lifecycle

The future result should reference verification/schema version, verification ID, run ID, workflow ID/revision/hash, artifact ID, trusted fixture/oracle ID/hash, artifact relative path/hash/size, execution status, verification status, timestamp, ordered check results, safe mismatch references, failure code and repair proposal ID where relevant. Avoid raw CSV values in logs unless they are synthetic and explicitly allowlisted; otherwise identify key/column and redact values.

Statuses: `VERIFICATION_PENDING` before checks; `VERIFYING` during checks; `VERIFIED` only when every mandatory check passes; `VERIFICATION_FAILED` for one or more failed checks; `VERIFICATION_BLOCKED` for missing/invalid trusted prerequisites; `VERIFICATION_ERROR` for unexpected verifier failure. Never convert missing evidence, malformed input or exception into success.

For a repaired run, bind verification to the exact approved proposal and repaired workflow hash, while preserving the original verification policy. Success only makes a revision eligible for a later separately authorized acceptance process. It does not set `REVISION_ACCEPTED` in this task.

## Security, resource and limitations

Use only a task-owned run directory and approved relative artifact references. Do not accept caller-supplied arbitrary paths for oracle or artifact. Establish conservative maximum file bytes, records, columns and field lengths before implementation; numeric limits remain to be set and boundary-tested. Avoid loading unbounded files wholly into memory. Diagnostics must sanitize machine paths and data. Do not modify the artifact or expected oracle to force a pass.

The proposed hash/result chain is not tamper-proof storage or a signature system. No production authenticity claim is made. CSV only; PDF/XLSX, general reconciliation, cloud storage and external services are out of scope. MNR-003.07 implementation, tests and browser integration are blocked and not complete.

See [verification contract](CSV_VERIFICATION_CONTRACT.md), [test plan](CSV_OUTCOME_VERIFICATION_TEST_PLAN.md) and [EVD-001-023](../../evidence/001-understand/MNR-003.07/EVIDENCE_RECORD.md). Do not begin MNR-003.08 automatically.
