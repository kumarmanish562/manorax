# Phase 001 Experiment Register

**Status: Register prepared; no experiment authorized or executed.** The entries below mirror proposed feasibility activities already present in `TASK_TRACKER.md`; their original MNR provenance remains unverified. No experiment result is implied.

| Experiment ID | Proposed question | Source task mapping | Current state | Required authorization / evidence |
|---|---|---|---|---|
| EXP-001 | Can an authorized browser demonstration be captured within an approved local fixture? | MNR-003.03 (owner-supplied subdivision; unverified) | BLOCKED / NOT_RUN | Approved scope, isolated fixture, expected outcome, security criteria; `TECHNICAL_EXPERIMENT.md` |
| EXP-002 | Can a constrained structured workflow be generated and validated against an approved schema? | MNR-003.04 (owner-supplied subdivision; unverified) | BLOCKED / NOT_RUN | Approved schema and operation allowlist; reject arbitrary executable browser code |
| EXP-003 | Can a supported workflow execute deterministically in the approved environment? | MNR-003.05 (owner-supplied subdivision; unverified) | BLOCKED / NOT_RUN | Environment readiness, fixture, procedure and actual assertions |
| EXP-004 | How do controlled interface mutations affect target identification and safe abstention? | MNR-003.06 (owner-supplied subdivision; unverified) | BLOCKED / NOT_RUN | Mutation set, denominator, approval/ambiguity rules and rollback criteria |
| EXP-005 | Does a proposed workflow produce the expected CSV content and structure? | MNR-003.07 (owner-supplied subdivision; unverified) | BLOCKED / NOT_RUN | Approved synthetic fixture, expected data and deterministic output assertions |
| EXP-006 | Do approved security and negative cases fail safely? | MNR-003.08 (owner-supplied subdivision; unverified) | BLOCKED / NOT_RUN | Approved threat cases and safe local boundary; no real accounts or sensitive data |

## MNR-003.01 task-prompt experiment sequence (proposed aliases)

The newly supplied MNR-003.01 prompt proposes EXP-001–EXP-012 for a different sequence than the six stable local proposal IDs above. No experiment has run, so the new sequence is recorded in [TECHNICAL_EXPERIMENT_PLAN.md](TECHNICAL_EXPERIMENT_PLAN.md) under temporary labels `P-EXP-001`–`P-EXP-012`. HRC-011 records this identifier conflict. Do not relabel or execute either sequence until Gate B owner review reconciles the crosswalk. All prompt-sequence results remain `NOT EXECUTED`.

| Temporary plan label | Prompt-proposed ID | Experiment | Related task |
|---|---|---|---|
| P-EXP-001 | EXP-001 | Controlled local fixture | MNR-003.02 |
| P-EXP-002 | EXP-002 | Browser interaction recording | MNR-003.03 |
| P-EXP-003 | EXP-003 | Structured workflow generation | MNR-003.04 |
| P-EXP-004 | EXP-004 | Deterministic browser replay | MNR-003.05 |
| P-EXP-005 | EXP-005 | Controlled selector failure | MNR-003.06 |
| P-EXP-006 | EXP-006 | Repair candidate generation | MNR-003.06 |
| P-EXP-007 | EXP-007 | Human approval enforcement | MNR-003.06 |
| P-EXP-008 | EXP-008 | Actual CSV outcome verification | MNR-003.07 |
| P-EXP-009 | EXP-009 | Unsupported action rejection | MNR-003.08 |
| P-EXP-010 | EXP-010 | Wrong-output rejection | MNR-003.08 |
| P-EXP-011 | EXP-011 | Verified revision persistence | MNR-003.09 |
| P-EXP-012 | EXP-012 | Execution without mandatory paid AI | MNR-003.09 |

## Execution and integrity rules (existing register identifiers)

- Allocate the next `EXP-NNN` only when an experiment is explicitly authorized; keep this register's proposal identifiers stable.
- Before execution, write the hypothesis, environment, procedure, sample/denominator, expected result and stopping conditions. Record actual versions and exact commands/results afterwards.
- Preserve failed, partial, ambiguous and not-run outcomes. Do not retrofit expected results after observing an outcome.
- Link the record to the task, related requirement (if approved), evidence ID and genuine commit SHA or `NONE`.
- `evidence/templates/TECHNICAL_EXPERIMENT.md` is blank guidance, not an experiment record. MNR-001.06 itself ran no technical experiment.

## MNR-003.09 reconciliation

The task-prompt sequence P-EXP-001–012 was reconciled against repository artifacts in [EXPERIMENT_RESULTS.md](EXPERIMENT_RESULTS.md). All are NOT RUN; P-EXP-011 and P-EXP-012 are blocked by absent implementations and current formal phase restrictions. This does not resolve HRC-011 or authorize experiments. The preconditions for P-EXP-011 are documented in [VERIFIED_REVISION_EXPERIMENT.md](VERIFIED_REVISION_EXPERIMENT.md); P-EXP-012 remains specified only in [the technical experiment plan](TECHNICAL_EXPERIMENT_PLAN.md). Existing proposal EXP-001–006 IDs remain unchanged.
