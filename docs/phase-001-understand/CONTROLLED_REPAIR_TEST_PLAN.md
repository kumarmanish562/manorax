# MNR-003.06 — Controlled Repair Test Plan

**Status: CONDITIONAL TEST PLAN — TESTS NOT IMPLEMENTED OR RUN.** The fixture, Recorder, workflow generator and executor are not implemented. Phase 001 remains PLANNED/NO-GO. Proposed test outcomes are not actual results.

| ID | Scenario | Expected result | Current status |
|---|---|---|---|
| CRT-001 | Normal V1 execution | Baseline run succeeds with actual output and trace | BLOCKED; executor/fixture absent |
| CRT-002 | Original locator on V2 | Actual controlled missing-locator failure at expected step | BLOCKED |
| CRT-003 | Missing locator classification | Confirmed pre-action `LOCATOR_NOT_FOUND` classified correctly | NOT RUN; no failure contract |
| CRT-004 | Suitable replacement exists | One bounded compatible candidate discovered | NOT RUN |
| CRT-005 | Repeat candidate ranking | Same inputs/policy yield identical scores/order | NOT RUN |
| CRT-006 | Candidate below 80 threshold | No repair proposed | NOT RUN |
| CRT-007 | Multiple candidates or lead under 15 | `AMBIGUOUS`; abstain | NOT RUN |
| CRT-008 | Unauthorized-origin candidate | Rejected before scoring/approval | NOT RUN |
| CRT-009 | Incompatible control/operation | Rejected; no repair candidate | NOT RUN |
| CRT-010 | Approval missing | No repaired execution | NOT RUN |
| CRT-011 | Approval denied | No repaired execution; original unchanged | NOT RUN |
| CRT-012 | Approval expired | Rejected | NOT RUN |
| CRT-013 | Proposal/candidate changed after approval | Approval invalidated; new decision required | NOT RUN |
| CRT-014 | Workflow revision/hash changed | Approval invalidated | NOT RUN |
| CRT-015 | Approval nonce already consumed/replayed | Rejected | NOT RUN |
| CRT-016 | Exact valid human approval | Only the exact approved patch may proceed | NOT RUN; no actual repair approval |
| CRT-017 | Original workflow preservation | Original content/hash/revision remains unchanged | NOT RUN |
| CRT-018 | Patch attempts forbidden field | Reject changes outside failed step's primary locator | NOT RUN |
| CRT-019 | Approved repaired execution fails | Preserve failure; no automatic retry or second repair | NOT RUN |
| CRT-020 | Repaired download completes | Status remains `VERIFICATION_PENDING` | NOT RUN |
| CRT-021 | Paid AI/runtime AI disabled | Deterministic policy works without AI/API | NOT RUN |
| CRT-022 | Previous side effect uncertain | Replay blocked; classify unknown/noneligible | NOT RUN |
| CRT-023 | Failure after click/download timeout | Do not classify as missing locator or replay | NOT RUN |
| CRT-024 | Candidate metadata privacy | No full DOM/page text/credential data collected or logged | NOT RUN |
| CRT-025 | Proposal/policy/workflow hash mismatch | Approval and execution blocked | NOT RUN |
| CRT-026 | V2 semantics differ from V1 | Candidate rejected even if label/role appears similar | BLOCKED; fixture absent |
| CRT-027 | Repair success vs output verification | No `VERIFIED`/`REVISION_ACCEPTED` before MNR-003.07 evidence | NOT RUN |
| CRT-028 | Experiment ID mapping | Task EXP-005–007 kept distinct from stable local EXP IDs until owner reconciliation | BLOCKED; HRC-011/015 |

## Future test layers

1. Pure synthetic unit tests for failure eligibility, candidate hard gates, deterministic scoring, ambiguity, proposal hash binding and patch restrictions.
2. Mock approval tests for missing, deny, expiry, replay, proposal mutation and workflow revision changes. Clearly label mock decisions; they are not real human approvals.
3. Controlled V1/V2 browser tests only after actual fixture/executor readiness and separate authorization.
4. Real application-level approval for a specific repair before any changed-locator execution; Codex implementation authorization does not satisfy this gate.
5. Preserve each run's denominator, candidate set, scores, failures, approvals/denials, original/pending hashes and sanitized evidence. Do not tune scoring after observing test outcomes.

## Stop conditions

Stop on unknown failure class, possible completed side effect, untrusted candidate evidence, nonunique/unauthorized candidate, origin/context change, score/threshold mismatch, stale/replayed approval, changed workflow, forbidden patch, or output verification failure. No retries, fallback locators, automatic approval or persistence. No tests run under current phase status.
