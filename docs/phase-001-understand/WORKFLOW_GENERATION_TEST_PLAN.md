# MNR-003.04 — Workflow Generation Test Plan

**Status: CONDITIONAL TEST PLAN — NO GENERATOR OR TESTS IMPLEMENTED/RUN.** Phase 001 remains PLANNED/NO-GO. Every result below is planned, blocked or not run, never a pass. MNR-003.03 input format conflict HRC-012 and absence of actual fixture/Recorder must be resolved before integration testing.

| ID | Scenario | Proposed expected result | Current status |
|---|---|---|---|
| WGT-001 | Valid finalized synthetic recording | Accepted only under explicitly selected synthetic test contract | NOT RUN; no test code |
| WGT-002 | Generate W-01 workflow | Correct ordered navigate, two select actions and policy-mapped download | NOT RUN |
| WGT-003 | Dropdown period/category mapping | Correct action/value/locator pairing and source trace | NOT RUN |
| WGT-004 | Known export control click | Maps to download only when independent fixture policy names exact control | NOT RUN |
| WGT-005 | Deterministic repeated generation | Equivalent canonical workflow for identical input/policy | NOT RUN |
| WGT-006 | Malformed JSON / duplicate object key | Reject before transformation; no partial output | NOT RUN |
| WGT-007 | Unsupported schema version | Reject with safe diagnostic | NOT RUN |
| WGT-008 | Missing/extra/incorrectly typed fields | Reject strict contract violation | NOT RUN |
| WGT-009 | Duplicate/missing/non-contiguous event sequence | Reject entire session | NOT RUN |
| WGT-010 | Out-of-order events | Reject; preserve event order, never sort away evidence | NOT RUN |
| WGT-011 | Unauthorized origin/host/scheme | Reject before emitting workflow | NOT RUN |
| WGT-012 | Wrong port, route, query, fragment or credentials | Reject destination or derive only from exact policy enums | NOT RUN |
| WGT-013 | Unknown event/action | Reject; do not silently omit | NOT RUN |
| WGT-014 | Sensitive or arbitrary input value | Reject without logging the value | NOT RUN |
| WGT-015 | Unknown, malformed or ambiguous locator | Reject or mark ineligible; no fallback | NOT RUN; uniqueness needs fixture |
| WGT-016 | Arbitrary click presented as download | Reject mapping unless exact export control is policy-approved | NOT RUN |
| WGT-017 | Missing/incomplete independent verification config | Do not emit execution-eligible workflow | NOT RUN |
| WGT-018 | JavaScript, Python, shell or arbitrary executable payload | Reject with zero execution capability | NOT RUN |
| WGT-019 | Active/incomplete recording or trace mismatch | Reject whole input; every action source reference must resolve | NOT RUN |
| WGT-020 | Actual Recorder export integration | Validate actual export, generate and inspect workflow traceability | BLOCKED; no Recorder or recording |
| WGT-021 | Synthetic vs actual provenance | Preserve explicit input classification in output/evidence | NOT RUN |
| WGT-022 | CLI invalid input and output overwrite | Nonzero failure, no unsafe/partial write, no overwrite without explicit authorization | NOT RUN; CLI absent |
| WGT-023 | Final output revalidation | Serialized workflow re-parses and passes strict output contract | NOT RUN |

## Validation layers after authorization

1. Unit tests for raw-session validation, each mapping, locator policy, rejection path, deterministic serialization and output-schema validation.
2. CLI tests for generate/validate commands, exit codes, paths, atomic output and overwrite behavior.
3. Synthetic fixtures explicitly labeled `synthetic_fixture`; synthetic success validates transformation logic only.
4. Actual Recorder integration only after a real authorized export exists and HRC-012 is resolved; report separately from synthetic tests.
5. No Playwright execution, browser action, repair, or downloaded-output success claim in MNR-003.04.

## Stop conditions

Stop implementation until mandatory Phase 001 gates are resolved. Once separately permitted, stop on any unsupported event, origin mismatch, secret/sensitive field, ambiguous policy, lost source-event trace, omitted action, nondeterministic canonical output, schema mismatch, or output-write risk. Do not install Pydantic/pytest or another dependency without applicable authorization. Do not stage, commit or push under the supplied task instruction.
