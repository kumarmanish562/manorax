# MNR-003.07 — CSV Outcome Verification Test Plan

**Status: CONDITIONAL TEST PLAN — TESTS NOT IMPLEMENTED OR RUN.** No verifier, trusted oracle file, fixture artifact, executor result or repaired download exists. Every outcome below is proposed.

| ID | Scenario | Expected result | Current status |
|---|---|---|---|
| CVT-001 | Correct exact W-01 synthetic CSV | All configured checks pass; `VERIFIED` only in a labeled unit test | NOT RUN |
| CVT-002 | Correct headers, identity and individual values | Accepted when all provenance/oracle checks also pass | NOT RUN |
| CVT-003 | Wrong report category | Reject as report identity mismatch | NOT RUN |
| CVT-004 | Wrong reporting period | Reject | NOT RUN |
| CVT-005 | Incorrect individual amount | Reject field mismatch | NOT RUN |
| CVT-006 | Incorrect records but matching total | Reject exact record mismatch | NOT RUN |
| CVT-007 | Missing expected record | Reject | NOT RUN |
| CVT-008 | Unexpected record | Reject | NOT RUN |
| CVT-009 | Duplicate record ID | Reject before keyed mapping | NOT RUN |
| CVT-010 | Missing required header | Reject | NOT RUN |
| CVT-011 | Duplicate header | Reject | NOT RUN |
| CVT-012 | Invalid row width | Reject | NOT RUN |
| CVT-013 | Malformed quoting/CSV syntax | Reject; no silent row discard | NOT RUN |
| CVT-014 | Empty file/header-only file | Reject when records are expected | NOT RUN |
| CVT-015 | Invalid numeric value | Reject malformed/non-finite/unsupported precision | NOT RUN |
| CVT-016 | Missing artifact | `ARTIFACT_NOT_FOUND` / failed result | NOT RUN |
| CVT-017 | Stale artifact from another run | Reject run/artifact identity mismatch | NOT RUN |
| CVT-018 | Integrity hash mismatch | Reject | NOT RUN |
| CVT-019 | Unsafe artifact path/traversal/symlink escape | Reject without reading outside run root | NOT RUN |
| CVT-020 | Missing trusted expected fixture/oracle | `VERIFICATION_BLOCKED`, never pass | BLOCKED; no oracle file |
| CVT-021 | Oversized file/rows/fields | Reject before unbounded allocation | NOT RUN; limits undecided |
| CVT-022 | Actual normal execution artifact | Record actual verifier decision and provenance | NOT EXECUTED; no executor/artifact |
| CVT-023 | Actual approved repaired artifact | Bind to genuine approval/proposal and record actual decision | NOT EXECUTED; no repaired run/approval |
| CVT-024 | AI/API disabled | Deterministic local verification requires no runtime AI | NOT RUN |
| CVT-025 | Wrong byte encoding or invalid UTF-8 | Reject; do not guess/decode with replacement | NOT RUN |
| CVT-026 | Extra/reordered headers | Reject according to exact policy | NOT RUN |
| CVT-027 | Wrong workflow revision/hash | Reject artifact/run mismatch | NOT RUN |
| CVT-028 | Wrong artifact ID or incomplete download status | Reject before parsing | NOT RUN |
| CVT-029 | Repaired output differs from original oracle | `VERIFICATION_FAILED`; no revision acceptance | NOT RUN |
| CVT-030 | Diagnostic redaction | Safe failure detail without leaking paths or unnecessary row values | NOT RUN |

## Validation layers after authorization

1. Unit tests with explicit synthetic rows covering all CVT cases and known expected decision.
2. Parser boundary tests for encoding, quoting, delimiters, size/row/field limits and duplicate keys.
3. Artifact path/provenance/hash tests in temporary task-owned directories, including traversal and symlink/reparse behavior on the supported target.
4. Actual normal executor artifact integration only after fixture/executor/output evidence exists.
5. Actual repaired artifact integration only after genuine application-level repair approval and successful repaired execution; keep separate from synthetic unit tests.
6. Do not claim MNR-003.07 integration or feasibility from synthetic test results alone.

## Stop conditions

Stop on missing/untrusted oracle, run identity mismatch, unsafe path, invalid data structure, unexpected file size, mismatched integrity, uncertain repaired-workflow approval, or any attempt to alter evidence to pass. No actual tests were run under current phase restrictions.
