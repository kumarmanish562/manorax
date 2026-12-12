# MNR-003.09 — Runtime AI Independence Experiment

**Experiment:** owner-supplied prompt EXP-012 (temporary `P-EXP-012`)

**Status:** BLOCKED / NOT RUN

**Result:** None. No runtime dependency or egress observation was made.

## Question

Can a supported, deterministic, bounded Manorax workflow complete its specified task when no paid AI service or remote AI endpoint is available at runtime?

## Preconditions

- Formal authorization, source/phase gates, and applicable DEP-001/002/004/013 are resolved.
- An approved local fixture, executable workflow, schema validator, and executor exist in a supported environment.
- The task has fixed synthetic inputs and an independent output oracle; no real account or personal data is used.
- Dependencies are pinned and inspected; the test environment can enforce and observe network egress. No paid service is provisioned or called.

These prerequisites are unmet. No executable workflow exists in the reviewed evidence, and current Phase 001 status blocks implementation. Therefore no meaningful execution/dependency experiment can run now.

## Proposed procedure when authorized

1. Freeze a workflow, fixture, oracle, dependency lock and environment manifest before the run.
2. Inspect source and dependency metadata for required runtime AI credentials/endpoints and identify any optional AI-only feature separately.
3. Run the bounded workflow with outbound network denied at the environment boundary and without AI credentials. Capture only sanitized process/network telemetry.
4. Verify the actual output independently against the fixed oracle; record command, versions, elapsed time if captured, exit/result, and any blocked connection attempt.
5. Repeat for the pre-registered trial count, then run a separately labeled optional-AI comparison only if authorized and available. Do not conflate an optional feature with core execution.

## Pass criteria and limits

Pass for the tested workflow only if all pre-registered trials complete the supported deterministic task, the independent oracle passes, and no mandatory AI endpoint/credential is required. Any failed output, required remote call, network-policy bypass, or ambiguous dependency is a fail/stop. This would support only the tested scope and environment; it would not establish universal or production reliability.

No command or network test was run for EXP-012. This protocol is not evidence of runtime independence or authorization to execute.
