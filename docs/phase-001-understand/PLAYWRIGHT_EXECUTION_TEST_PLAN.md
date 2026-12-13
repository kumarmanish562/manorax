# MNR-003.05 — Playwright Execution Test Plan

**Status: CONDITIONAL TEST PLAN — TESTS NOT IMPLEMENTED OR RUN.** No executor, fixture, Recorder or generated workflow exists; Phase 001 remains PLANNED/NO-GO. All expected outcomes are future criteria, not observed results.

| ID | Scenario | Proposed expected result | Current status |
|---|---|---|---|
| PET-001 | Verify implementation permission and dependencies | Formal gates, supported environment and reviewed runtime/dependency versions recorded before code | BLOCKED; Phase 001 NO-GO |
| PET-002 | Load a valid synthetic workflow | Independent validator accepts only supported version/fields/actions | NOT RUN; no validator |
| PET-003 | Malformed/oversized/duplicate-key JSON | Rejected before browser launch; no partial output | NOT RUN |
| PET-004 | Unsupported schema/action/extra fields | Rejected fail-closed | NOT RUN |
| PET-005 | Workflow-supplied origin differs from trusted policy | Rejected; workflow cannot grant authorization | NOT RUN |
| PET-006 | Wrong scheme/host/port or route/query | Rejected before navigation | NOT RUN |
| PET-007 | Redirect to external or non-allowlisted destination | Blocked and run stopped | NOT RUN |
| PET-008 | External subresource/WebSocket/pop-up/new page | Rejected or explicitly blocked under documented policy | NOT RUN |
| PET-009 | Isolated context | Fresh non-persistent context; no user profile/cookies/auth state reused | NOT RUN |
| PET-010 | Navigate to verified W-01 route | Approved route loads within bounded timeout | BLOCKED; fixture absent |
| PET-011 | Select approved period/category | Correct policy-approved option selected in action order | BLOCKED; fixture absent |
| PET-012 | Unique primary locator | Exactly one match; strict action; ambiguity fails | BLOCKED; fixture absent |
| PET-013 | Ambiguous/missing locator | Fail closed; no `.first()`, `.nth()`, force or alternative fallback | NOT RUN |
| PET-014 | Unsupported/sensitive action value | Rejected before dispatch and excluded from logs | NOT RUN |
| PET-015 | Step timeout | Structured failure and stop; no automatic retry | NOT RUN |
| PET-016 | Timeout after possible side effect | Mark `outcome_unknown`, halt; do not replay side effect | NOT RUN |
| PET-017 | Download success | Expected source and safe fixed artifact path recorded before context cleanup | BLOCKED; fixture absent |
| PET-018 | Download timeout/failure/wrong source | Failure reported; no false success or stale-artifact acceptance | NOT RUN |
| PET-019 | Path traversal/overwrite/oversized download | Rejected; no write outside unique run directory | NOT RUN |
| PET-020 | Run-result schema | Ordered per-step result references correct workflow/source steps and safe error codes | NOT RUN |
| PET-021 | Cleanup after pass/failure | Browser/context closed; only approved artifacts retained | NOT RUN |
| PET-022 | Repeated deterministic synthetic runs | Same actions/policy behave equivalently over predeclared clean runs; no hidden retries | NOT RUN |
| PET-023 | Full W-01 end-to-end | Actual generated workflow executes only against verified fixture in isolated browser | BLOCKED; fixture, generator and workflow absent |
| PET-024 | Actual Recorder-to-Workflow-to-Engine integration | Real sanitized recording transformed and executed with source trace intact | NOT EXECUTED; no Recorder/export/generator |
| PET-025 | Independent CSV correctness | Leave full expected-row verification to MNR-003.07; engine result does not claim business correctness | NOT RUN; MNR-003.07 not reached |
| PET-026 | AI/network-independent execution | Core approved local workflow runs without AI/API or paid service | NOT RUN |

## Validation layers after authorization

1. Pure unit tests for policy parsing, workflow validation, action dispatch selection, result classification and artifact path handling.
2. Browser integration against the actual synthetic loopback fixture, only in an isolated context and supported environment.
3. Negative security cases for origin/redirect/network/action/locator/path/size rules before a positive browser run.
4. Reproducibility with a predeclared number of fresh runs and recorded denominator; no averaging away any safety violation.
5. Keep MNR-003.07 output verification separate. A downloaded file or successful click alone is not correct outcome evidence.

## Stop conditions

Do not install Playwright or browsers, implement or run code while formal restrictions remain. Stop on any unauthorized request/redirect, unexpected page/frame, ambiguous locator, sensitive value, unbounded wait, unexpected artifact path, uncertain side effect or unsafe cleanup. No retry, selector fallback or healing. Do not stage, commit or push under the task brief.
