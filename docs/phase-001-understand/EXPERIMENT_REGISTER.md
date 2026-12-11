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

## Execution and integrity rules

- Allocate the next `EXP-NNN` only when an experiment is explicitly authorized; keep this register's proposal identifiers stable.
- Before execution, write the hypothesis, environment, procedure, sample/denominator, expected result and stopping conditions. Record actual versions and exact commands/results afterwards.
- Preserve failed, partial, ambiguous and not-run outcomes. Do not retrofit expected results after observing an outcome.
- Link the record to the task, related requirement (if approved), evidence ID and genuine commit SHA or `NONE`.
- `evidence/templates/TECHNICAL_EXPERIMENT.md` is blank guidance, not an experiment record. MNR-001.06 itself ran no technical experiment.
