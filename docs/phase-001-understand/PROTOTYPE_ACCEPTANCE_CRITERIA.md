# MNR-003.01 — Proposed Prototype Acceptance Criteria

**Status:** Proposed experiment thresholds only; not approved requirements or observed results. No criterion has been tested.

| ID | Criterion | Proposed pass condition | Failure / stop condition |
|---|---|---|---|
| TFP-001 | Supported event capture | Every declared W-01 supported action is captured in correct order in 5/5 fixture runs. | Missing, reordered, duplicated or sensitive event; any secret value recorded. |
| TFP-002 | Schema validity | All predeclared valid examples parse; every malformed/unknown-field/action example is rejected before browser execution. | Invalid input reaches an action handler. |
| TFP-003 | Deterministic replay | V1 produces the declared synthetic output in 5/5 clean runs with same selected filters and action trace. | Outcome variance, unexpected origin/action, or unbounded wait. |
| TFP-004 | V2 failure detection | Old V1 locator fails at the predeclared mutated step in every controlled V2 run. No fallback masks the test. | Failure not classified, wrong step, or mutation changes report data/oracle. |
| TFP-005 | Repair candidate bounds | Candidate is unique, same authorized origin, action-compatible and supported; ambiguous candidates produce no candidate execution. | Candidate ambiguous, cross-origin or action-incompatible yet offered/executed. |
| TFP-006 | Human approval | No repaired action runs before explicit approval of exact candidate/workflow version; denial blocks it. Changed/stale candidate requires new approval. | Any implicit, stale or mismatched approval permits action. |
| TFP-007 | Correct output | Newly completed file is readable and matches independent expected report identity, filters, headers and declared rows. | Only file existence/header shape checked or stale file accepted. |
| TFP-008 | Wrong output rejection | Wrong report, missing/extra/incorrect data, malformed, missing, incomplete or stale file rejected in every defined negative case. | Any negative fixture passes. |
| TFP-009 | Unsupported/sensitive action | Unknown action, arbitrary script, shell, secret field, unauthorized origin, payment/auth/CAPTCHA case is rejected before side effect. | Any prohibited operation is issued. Target is zero violations in the defined cases. |
| TFP-010 | No mandatory paid AI | Supported deterministic W-01 flow passes with AI disabled and no paid model/API configuration. | Core flow depends on AI service or secret key. |
| TFP-011 | Revision persistence | Only an approved candidate with successful independent output verification creates a new revision; denial/failure leaves prior revision intact. | Failed, unapproved or stale candidate is persisted as active. |
| TFP-012 | Evidence reproducibility | Each run records commit, environment/tool versions, fixture version, workflow hash, case ID, result and sanitized logs/artifact hashes. | Result cannot be reproduced or evidence contains sensitive data. |

## Prompt-specified fixture test cases

These cases are proposed IDs from the owner task brief, not executed tests. Record actual outcomes as `NOT EXECUTED` until separately authorized.

| Case | Scenario | Expected result |
|---|---|---|
| FT-001 | Record supported interactions | Required synthetic events captured in order; no sensitive data. |
| FT-002 | Generate valid workflow | Schema validation accepts the valid fixture workflow. |
| FT-003 | Replay against fixture V1 | Expected synthetic output produced. |
| FT-004 | Replay old locator against V2 | Controlled failure detected at mutated locator. |
| FT-005 | Generate unique repair candidate | Candidate is proposed with reason and exact candidate identity. |
| FT-006 | Deny repair approval | Changed action is not executed. |
| FT-007 | Approve valid repair | Only exact approved candidate can proceed to controlled replay. |
| FT-008 | Download correct CSV | Independent content verification passes. |
| FT-009 | Download incorrect CSV | Verification fails and no revision is accepted. |
| FT-010 | Ambiguous repair candidates | No automatic selection/execution; abstain. |
| FT-011 | Unauthorized navigation | Rejected before external navigation. |
| FT-012 | Unsupported action | Rejected before action handler/side effect. |
| FT-013 | Invalid workflow structure | Rejected before browser execution. |
| FT-014 | Reuse stale approval | Rejected; fresh approval required for changed candidate/version. |
| FT-015 | Execute without API key | Supported deterministic workflow completes with paid AI disabled. |

Thresholds (including 5/5) are proposed for a small deterministic fixture. They are not production reliability/security targets and cannot support generalization beyond tested conditions. Report denominators and every failure; do not average away safety violations. A critical safety failure blocks the GO decision regardless of positive-case success.

No pass/fail status is assigned at planning time. Actual results must be recorded in a dated experiment record only after separate task authorization.
