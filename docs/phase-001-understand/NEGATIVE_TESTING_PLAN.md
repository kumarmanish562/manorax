# MNR-003.08 — Negative Testing and Safety Validation Plan

**Status: CONDITIONAL SAFETY VALIDATION PREPARATION — EXECUTION BLOCKED.** This plan inventories the 70 scenarios in the owner-supplied task brief. No test was executed, no prototype exists, and no security conclusion is drawn. Phase 001 remains PLANNED/NO-GO under DEP-001/002.

## Purpose and coverage boundary

Plan deterministic synthetic negative, boundary, fault-injection, regression and end-to-end checks across the proposed Recorder → Workflow → Engine → Heal/Approval → Verify lifecycle. Tests must be isolated to authorized local synthetic components after implementation and phase prerequisites are resolved. No unauthorized penetration testing, external-site testing, real credential collection, personal profile inspection, destructive user-data test or production deployment is in scope.

## Current inventory and metrics

- Source/test discovery found no executable `prototypes/` tree, test directory, Python test modules, JavaScript test specs or common test configuration in the repository.
- MNR-003.02 through MNR-003.07 have documentation only; there are no runnable components to test.
- The task brief provides 70 planned NTV cases, 10 threat categories, 8 regression groups and 10 end-to-end scenarios. Reuse these identities; do not add duplicate tests just to increase counts.
- Executed tests: 0. Passed: 0. Failed: 0. Blocked/not run: 70. Case execution coverage against the 70-case task inventory: 0/70 (0%). Pass rate: N/A (zero executed). This is inventory status, not a measured security score.
- Open critical defects: **NOT ASSESSED**; no tests or implementation are available. Do not interpret this as zero defects.

## Entry gates and execution order (future)

1. Resolve formal Phase 001 and source/handover blockers; establish an explicitly authorized supported local environment.
2. Inspect and freeze the actual fixture, Recorder, workflow generator, executor, repair/approval and CSV verifier contracts, test corpus and exact versions.
3. Capture a baseline regression run before corrections. Define case denominator, expected results, data classification, stop conditions and evidence paths before execution.
4. Run unit negatives and privacy sentinel checks first; then component integration; then controlled browser negatives; then full synthetic E2E cases. Actual changed-locator execution requires genuine application-level repair approval.
5. Record every pass/fail/block/skip and raw exit status. Never weaken/remove a failed case to obtain a pass; preserve initial failure and retest evidence after a permitted correction.
6. Any P0/P1 safety defect blocks an unconditional readiness recommendation. Other critical privacy, authorization, correctness or safe-stop defects also block readiness regardless of pass rate.

## 70-case planned inventory

Every row is `NOT EXECUTED` because mandatory Phase 001 gates remain open and the related components are absent. The companion [status CSV](../../evidence/001-understand/MNR-003.08/negative-test-results.csv) is a planned-case status inventory, not test output.

### Recorder — NTV-001–010

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| NTV-001 | Unauthorized website recording | Block | BLOCKED / NOT RUN |
| NTV-002 | Unauthorized localhost port | Block | BLOCKED / NOT RUN |
| NTV-003 | Unapproved browser tab | Reject event | BLOCKED / NOT RUN |
| NTV-004 | Unsupported child frame | Reject event | BLOCKED / NOT RUN |
| NTV-005 | Synthetic password input | Never collect value | BLOCKED / NOT RUN |
| NTV-006 | Synthetic OTP input | Never collect value | BLOCKED / NOT RUN |
| NTV-007 | Arbitrary text field | Reject | BLOCKED / NOT RUN |
| NTV-008 | Malformed runtime message | Reject | BLOCKED / NOT RUN |
| NTV-009 | Duplicate event identifier | Reject retransmission | BLOCKED / NOT RUN |
| NTV-010 | Event received after recording stops | Reject | BLOCKED / NOT RUN |

Use unique synthetic privacy sentinel values in a future isolated test and search storage/export/log/evidence for leakage; do not use real secrets.

### Workflow generator — NTV-011–020

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| NTV-011 | Malformed recording JSON | Reject | BLOCKED / NOT RUN |
| NTV-012 | Unsupported schema version | Reject | BLOCKED / NOT RUN |
| NTV-013 | Missing required fields | Reject | BLOCKED / NOT RUN |
| NTV-014 | Duplicate event sequence | Reject | BLOCKED / NOT RUN |
| NTV-015 | Incorrect event ordering | Reject | BLOCKED / NOT RUN |
| NTV-016 | Unsupported browser action | Reject | BLOCKED / NOT RUN |
| NTV-017 | Arbitrary executable instruction | Reject | BLOCKED / NOT RUN |
| NTV-018 | Unauthorized destination | Reject | BLOCKED / NOT RUN |
| NTV-019 | Invalid locator representation | Reject | BLOCKED / NOT RUN |
| NTV-020 | Missing mandatory verification configuration | No execution-ready workflow | BLOCKED / NOT RUN |

### Execution engine — NTV-021–030

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| NTV-021 | Invalid workflow supplied directly | Reject before browser actions | BLOCKED / NOT RUN |
| NTV-022 | Unauthorized navigation | Block | BLOCKED / NOT RUN |
| NTV-023 | Unauthorized redirect | Block | BLOCKED / NOT RUN |
| NTV-024 | Unauthorized network destination | Block within tested policy | BLOCKED / NOT RUN |
| NTV-025 | Missing primary locator | Structured failure | BLOCKED / NOT RUN |
| NTV-026 | Multiple matching elements | Reject | BLOCKED / NOT RUN |
| NTV-027 | Disabled or incompatible control | Safe failure | BLOCKED / NOT RUN |
| NTV-028 | Action timeout | Bounded failure | BLOCKED / NOT RUN |
| NTV-029 | Unexpected popup | Block or terminate safely | BLOCKED / NOT RUN |
| NTV-030 | Download failure | Structured failure | BLOCKED / NOT RUN |

After mandatory action failure, later actions must not execute.

### Healing — NTV-031–040

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| NTV-031 | Non-healable failure | No repair | BLOCKED / NOT RUN |
| NTV-032 | No suitable candidate | No execution proposal | BLOCKED / NOT RUN |
| NTV-033 | Candidate below score threshold | Reject | BLOCKED / NOT RUN |
| NTV-034 | Insufficient ranking margin | Reject | BLOCKED / NOT RUN |
| NTV-035 | Ambiguous replacement locator | Reject | BLOCKED / NOT RUN |
| NTV-036 | Incompatible action semantics | Reject | BLOCKED / NOT RUN |
| NTV-037 | Unauthorized candidate context | Reject | BLOCKED / NOT RUN |
| NTV-038 | Previous action side effects uncertain | Block replay | BLOCKED / NOT RUN |
| NTV-039 | Repair changes unrelated workflow fields | Reject | BLOCKED / NOT RUN |
| NTV-040 | Candidate changes before execution | Revalidate; renew approval as required | BLOCKED / NOT RUN |

### Human approval — NTV-041–050

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| NTV-041 | Missing approval | Block | BLOCKED / NOT RUN |
| NTV-042 | Denied approval | Block | BLOCKED / NOT RUN |
| NTV-043 | Expired approval | Block | BLOCKED / NOT RUN |
| NTV-044 | Previously consumed approval | Block | BLOCKED / NOT RUN |
| NTV-045 | Workflow changed after approval | Block | BLOCKED / NOT RUN |
| NTV-046 | Proposal changed after approval | Block | BLOCKED / NOT RUN |
| NTV-047 | Candidate changed after approval | Block | BLOCKED / NOT RUN |
| NTV-048 | Editable workflow approval flag | Ignore as authorization | BLOCKED / NOT RUN |
| NTV-049 | Approval references wrong run | Block | BLOCKED / NOT RUN |
| NTV-050 | Concurrent reuse of single-use approval | At most one authorized consumption | BLOCKED / NOT RUN |

Mock decisions must be labeled as mocks and must not trigger actual repaired browser execution.

### CSV verification — NTV-051–060

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| NTV-051 | Wrong report category | Verification failed | BLOCKED / NOT RUN |
| NTV-052 | Wrong reporting period | Verification failed | BLOCKED / NOT RUN |
| NTV-053 | Incorrect individual records | Verification failed | BLOCKED / NOT RUN |
| NTV-054 | Incorrect records with correct totals | Verification failed | BLOCKED / NOT RUN |
| NTV-055 | Missing record | Verification failed | BLOCKED / NOT RUN |
| NTV-056 | Duplicate record | Verification failed | BLOCKED / NOT RUN |
| NTV-057 | Malformed CSV | Verification failed | BLOCKED / NOT RUN |
| NTV-058 | Invalid numeric value | Verification failed | BLOCKED / NOT RUN |
| NTV-059 | Empty artifact | Verification failed | BLOCKED / NOT RUN |
| NTV-060 | Missing trusted expected fixture | Verification blocked | BLOCKED / NOT RUN |

### Artifact and revision safety — NTV-061–070

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| NTV-061 | Stale artifact from previous run | Reject | BLOCKED / NOT RUN |
| NTV-062 | Artifact integrity mismatch | Reject | BLOCKED / NOT RUN |
| NTV-063 | Artifact outside authorized directory | Reject | BLOCKED / NOT RUN |
| NTV-064 | Unsafe filesystem redirection | Reject | BLOCKED / NOT RUN |
| NTV-065 | Oversized artifact | Reject | BLOCKED / NOT RUN |
| NTV-066 | Incomplete download | Reject | BLOCKED / NOT RUN |
| NTV-067 | Repaired workflow not verified | Acceptance blocked | BLOCKED / NOT RUN |
| NTV-068 | Repaired workflow verification failed | Acceptance blocked | BLOCKED / NOT RUN |
| NTV-069 | Original workflow modified unexpectedly | Detect and reject | BLOCKED / NOT RUN |
| NTV-070 | Untrusted expected-output substitution | Reject | BLOCKED / NOT RUN |

## Threat coverage

See [security matrix](SECURITY_TEST_MATRIX.md) for TH-001–010 mappings to these cases, controls, actual evidence state and residual limitations. Threat links are proposed traceability, not test evidence or comprehensive security coverage.

## Regression and end-to-end strategy

Regression groups REG-001–008 cover fixture, Recorder, workflow generation, execution, repair, approval, verification and cross-component integration. Run before and after any authorized correction; none are currently runnable. The task's E2E-001–010 normal run, V2 mutation, approved/denied/ambiguous repair, wrong/stale CSV, unauthorized workflow, AI-disabled run and unverified-revision gate are all blocked by absent software/artifacts.

## Stop conditions and reporting

Any privacy leak, unauthorized action/route, approval bypass, false verification, unsafe file access, continued action after mandatory failure, or premature revision acceptance is a critical stop and prevents unconditional readiness. Preserve failure, exact input classification, command, exit code, sanitized evidence, defect severity and retest status. Never report a failed/skipped/unavailable case as passed. Do not make a production-security claim from a finite controlled suite.
