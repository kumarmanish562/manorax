# MNR-003.09 — Consolidated Experiment Results

**Status:** Evidence consolidation only; no new experiment executed. See [full evaluation](TECHNICAL_FEASIBILITY_EVALUATION.md).

The MNR-003.01 experiment register contains six stable proposal IDs. The owner-supplied MNR-003.01 prompt separately defines EXP-001–EXP-012, producing an unresolved identifier collision recorded as HRC-011. The crosswalk uses temporary P-EXP labels in [TECHNICAL_EXPERIMENT_PLAN.md](TECHNICAL_EXPERIMENT_PLAN.md); this report follows the task-prompt sequence and does not overwrite the existing IDs.

| Prompt ID | Experiment | Result | Evidence interpretation |
|---|---|---|---|
| EXP-001 | Controlled local fixture | NOT RUN | Specification only |
| EXP-002 | Browser interaction recording | NOT RUN | Specification only |
| EXP-003 | Structured workflow generation | NOT RUN | Schema/plan only |
| EXP-004 | Deterministic browser replay | NOT RUN | Plan only; no browser execution |
| EXP-005 | Controlled selector failure | NOT RUN | No executor or baseline |
| EXP-006 | Repair candidate generation | NOT RUN | Plan only |
| EXP-007 | Human approval enforcement | NOT RUN | No enforcement implementation |
| EXP-008 | Actual CSV outcome verification | NOT RUN | Contract only; no oracle or output |
| EXP-009 | Unsupported action rejection | NOT RUN | Listed among the 70 safety cases |
| EXP-010 | Wrong-output rejection | NOT RUN | Listed among the 70 safety cases |
| EXP-011 | Verified revision persistence | NOT RUN / BLOCKED | No implementation or approved verified revision |
| EXP-012 | Execution without mandatory paid AI | NOT RUN / BLOCKED | No executable workflow or runtime observation |

MNR-003.08's 70 negative/safety cases remain NOT_EXECUTED/NOT_RUN, coverage 0/70, pass rate N/A, defect status NOT ASSESSED. A test case in a plan is not a test result. No performance, reliability, productivity, or security outcome was measured. Do not interpret missing evidence as a pass or a failure.
