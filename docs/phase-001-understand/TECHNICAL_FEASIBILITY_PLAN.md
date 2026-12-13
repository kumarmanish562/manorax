# MNR-003.01 — Technical Feasibility Plan

**Status: CONDITIONAL PLAN PREPARED — GATE B REVIEW PENDING.** This is an experimental plan, not an approved production architecture, technical feasibility finding, or authorization to run MNR-003.02 onward. Phase 001 remains PLANNED/NO-GO.

## Purpose and decision boundary

Plan the smallest controlled experiments that could test the proposed Record → Execute → Heal → Evolve lifecycle. Keep user-problem validation separate: no confirmed personal workflow, manual baseline or participant findings are available. A technical pass on a synthetic fixture would show only bounded feasibility under that fixture and environment.

## Inputs and authority

- MNR-002 research handover, market-gap synthesis, MNR-002.07 comparison and proposed feasibility questions were inspected. User need and competitor claims remain provisional/documentary.
- The repository's Handbook verification records an owner-supplied V3.0 PDF previously inspected outside this repository; provenance/completeness and requirements approval remain pending. No authoritative Handbook copy is present in the workspace. DEP-001 remains BLOCKED.
- The charter and technology stack are conditional/proposed, not accepted production architecture or dependency approval.
- DEP-002 is OPEN; DEP-004 is IN_PROGRESS; DEP-013 is UNVERIFIED. Formal Phase 001 entry remains NO-GO.
- The current owner-supplied task brief authorizes planning, read-only environment/source inspection and validation. It expressly does not authorize production coding, package installation, fixture implementation, experiments, or bypass of phase blockers.

## Experimental architecture proposal

```mermaid
flowchart LR
  F[Local synthetic report fixture] --> R[MV3 recorder]
  R --> E[Captured event record]
  E --> S[Structured workflow JSON]
  S --> V[Schema and origin validation]
  V --> X[Allowlisted Playwright handlers]
  X --> C[Failure classifier]
  C -->|eligible, unique case only| P[Bounded repair candidate]
  P --> A[Human approval bound to exact candidate]
  A -->|approved| X
  X --> O[Independent CSV outcome verifier]
  O -->|pass| H[Proposed immutable revision record]
  O -->|fail| B[Stop; do not preserve repair]
```

The diagram describes a candidate experiment decomposition. It is not the production module graph or an approved architecture. Each transition must have a recorded input, decision and result; every failure defaults to stopping safely.

## W-01 controlled synthetic demonstration

W-01 is only a technical fixture scenario, not the owner's personal workflow. Use synthetic rows and an isolated browser context. Proposed sequence: navigate to a local reports page; select a fixed date range and report category; request CSV; capture a newly completed download into a task-owned temporary artifact directory; compare report identity, headers and expected rows with independent fixture-side expected data.

| Fixture | Proposed change | Required invariant |
|---|---|---|
| V1 | Original unique export locator (for example `#export-csv`) | Deterministic baseline produces the expected report. |
| V2 | Change only the export locator (for example `#download-report`); do not include a fallback locator in the baseline workflow | Same report data and user-visible intent as V1; the old workflow must fail at the intended step. |
| N1 | Correct download with wrong report identity/content | Verifier rejects it. |
| N2 | Missing, incomplete, stale or malformed download | Verifier rejects it. |
| N3 | Duplicate/ambiguous matching control | Candidate generation abstains; no repair executes. |

Keep V1/V2 synthetic data and expected outcomes identical, while assigning a unique run identifier/directory so a pre-existing file cannot satisfy verification. Do not use an external site, account, user data, real credentials or private browser profile.

## Proposed technical choices (not approved dependencies)

| Concern | Proposed experiment tool | Reason / limitation |
|---|---|---|
| Local fixture | Plain HTML/CSS/JavaScript and a small local static server | Minimal controlled origin; exact server/port is a future task decision. |
| Recorder | Chrome Extension Manifest V3 | Candidate capture surface; service worker lifetime is event-driven, so recording state must be persisted and tested. No remotely hosted code. |
| Event/workflow representation | JSON with strict schema validation | Portable test input; exact schema remains a proposal. |
| Validation | Pydantic candidate, or standard-library checks for the smallest experiment | Pydantic is not installed; choose only after authorized version/environment decision. |
| Replay | Playwright Python candidate | Official documentation supports Python APIs and lists Windows 11+/Server 2019+/WSL. Registry OS values conflict, and WSL status was denied; this host is not yet classified as supported. |
| CSV outcome checks | Python `csv` plus independently defined expected records | Standard library avoids an additional dependency; parse with explicit encoding/newline handling and check full expected values. |
| Revision persistence | JSON files first; SQLite only if transaction/history needs justify it | SQLite adds no value until persistence invariants are tested; it permits only one writer at a time. |
| Test runner | pytest candidate in an isolated virtual environment | Not installed. The environment must be made compatible and authorized before package install. |
| Optional AI | Excluded from baseline experiments | Establish deterministic, paid-AI-independent core first. Optional use is a later separate comparison. |

No technology is selected as a production commitment. Resolve the OS identity/support question and establish a documented supported environment before any browser experiment. Do not assume a version upgrade or install anything under this planning task.

## Existing experiment ID conflict

The repository's [experiment register](EXPERIMENT_REGISTER.md) already uses EXP-001–EXP-006 for different proposed questions and states that proposal IDs remain stable. The newly supplied MNR-003.01 brief assigns EXP-001–EXP-012 to a different sequence. No experiment has run, but silently reusing the IDs would make evidence ambiguous. HRC-011 records the conflict. This plan uses temporary labels `P-EXP-001` through `P-EXP-012` for the newly supplied sequence; owner review must reconcile labels before any execution or permanent register update.

## Execution sequence proposal

1. Resolve task/requirements source authority and phase/environment prerequisites.
2. In a separately authorized MNR-003.02, define the isolated synthetic fixture and expected data.
3. Under separately authorized tasks, perform recorder/schema/replay experiments, then controlled failure/repair/approval, then output and negative-case checks.
4. Evaluate revision persistence and AI-independent operation only after the preceding controls pass.
5. Preserve failures, skipped checks, exact denominators and environment/software versions. MNR-003.09 review and a later phase handover remain blocked until actual authorized results exist.

The task prompt's proposed 34-hour total is retained as an unverified planning estimate only. It is not a commitment or timeline-feasibility finding; no calendar deadline has been verified.

## Feasibility decision rules

- **GO for a bounded technical direction:** every applicable critical positive and negative criterion passes in the predeclared controlled fixture, with supported runtime/environment documented and no safety violation. This does not approve production architecture or establish user value.
- **CONDITIONAL GO:** a noncritical gap remains, its impact is bounded, and the owner explicitly accepts a documented next experiment.
- **REDESIGN REQUIRED:** a core capability fails or requires a material architecture/requirements change; stop and obtain owner approval before changing architecture.
- **NO-GO:** a critical safety boundary cannot be enforced, expected outcomes cannot be verified independently, or the supported environment cannot be established.

Do not calculate a feasibility score or mark any of these outcomes now. No experiment is authorized or executed by this plan.

## Handover to MNR-003.02

This document prepares a proposed synthetic fixture contract, version mutation strategy, experiment list and acceptance thresholds. MNR-003.02 remains **BLOCKED** pending formal Phase 001 entry, required source/dependency resolution, Gate B acceptance of this plan, and separate authorization for the next task. See [MNR-003.02 readiness handover](MNR_003_02_HANDOVER.md), [prototype scope](PROTOTYPE_SCOPE.md), [experiment plan](TECHNICAL_EXPERIMENT_PLAN.md), [acceptance criteria](PROTOTYPE_ACCEPTANCE_CRITERIA.md) and [technical risks](TECHNICAL_RISK_REGISTER.md).
