# Phase 003 — Design

**Lifecycle status:** PLANNED; formal entry NOT MET / NO-GO.
**Permitted activity:** conditional planning preparation only, as authorized by the owner on 2026-12-16.
**Formal Phase 003 execution:** not authorized.
**Next lifecycle phase:** Phase 004 — Build, only after Phase 003 exit and explicit authorization.

## Purpose and lifecycle position

Phase 003 is intended to translate approved product requirements into technical designs and contracts. Any proposed design must trace to an approved requirement and retain its provenance. Requirements, MVP scope, feasibility, technologies and controls must not be represented as approved or proven merely because they appear in planning material.

The project lifecycle recorded in owner-supplied planning material is:

| Phase | Name | Intended responsibility |
|---|---|---|
| 000 | Setup & Initialization | Establish project, source, repository and environment foundations. |
| 001 | Understand | Investigate the problem, users and technical feasibility. |
| 002 | Plan | Define product requirements, scope, risks, acceptance and execution plans. |
| 003 | Design | Prepare traceable technical designs and contracts from approved inputs. |
| 004 | Build | Implement an approved design. |
| 005 | Test | Verify behavior, safety, security and quality. |
| 006 | Review | Assess readiness and engineering quality. |
| 007 | Deploy | Prepare and verify an authorized release. |
| 008 | Automate | Establish approved repeatable engineering operations. |
| 009 | Final Submission | Prepare verified deliverables for an applicable, verified program. |

This sequence is a lifecycle plan; it is not evidence that any phase has passed its gate.

## Current evidence-based status

- Phase 000 remains blocked; formal acceptance and approved handover are not established.
- Phase 001 remains incomplete/NO-GO with unresolved research, feasibility and inherited entry criteria.
- Phase 002 was authorized for conditional planning preparation, but its formal entry and exit remain unmet. The [Phase 002 assessment](../phase-002-plan/PHASE_002_REPORT.md) records NOT COMPLETE / NO-GO and the [handover draft](../phase-002-plan/HANDOVER.md) records Phase 003 progression as not authorized.
- The MNR-005.06 report and handover are in the repository at commit `cb145813d476109d1b8157af0c59dfe07e1e54ae`; publication of those documents does not constitute phase acceptance.
- The owner authorized preliminary Phase 003 planning preparation on 2026-12-16. That authorization does not waive Phase 002 exit criteria or authorize formal Phase 003 execution, architecture approval, production implementation, installation, or remote changes.

## Source authority and constraints

The owner confirmed the complete external Handbook V3.0 PDF authoritative on 2026-12-14. Its SHA-256, inspection scope and limitations are recorded in [Handbook verification](../phase-001-understand/HANDBOOK_VERIFICATION.md). The PDF is outside this repository, and visual rendering was not performed. The source hierarchy remains proposed; unresolved source conflicts must be preserved and clarified rather than silently resolved.

The repository's current dependency and phase-entry records govern status. Proposed technologies in `docs/master/TECHNOLOGY_STACK.md` are not architecture or installation approval. Follow `AGENTS.md`, `SECURITY.md` and the [phase handover protocol](../master/PHASE_HANDOVER_PROTOCOL.md).

## Dependency snapshot

The table reproduces current status labels from the [inherited dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md); consult that register for evidence, owners, severity and corrective actions.

| Dependency | Current status |
|---|---|
| DEP-001 | RESOLVED — source identity/authority confirmed; residual conflicts remain. |
| DEP-002 | OPEN — formal Phase 000 acceptance/handover absent. |
| DEP-003 | OPEN — exact event, edition and rules unverified. |
| DEP-004 | IN_PROGRESS — candidate Python target; persistent environment/compatibility incomplete. |
| DEP-005 | PARTIALLY_VERIFIED — some repository/ref evidence; owner identity/settings and main reconciliation remain. |
| DEP-006 | OWNER_VERIFICATION_REQUIRED — actual ChatGPT Project/settings evidence absent. |
| DEP-007 | BLOCKED — live GitHub Projects access/configuration unverified. |
| DEP-008 | OPEN — commercial name clearance incomplete; MANORAX remains provisional. |
| DEP-009 | OWNER_APPROVED — limited to original owner-authored software contributions; other rights/publication are separate. |
| DEP-010 | OPEN — brand rights/distribution and accessibility findings unresolved. |
| DEP-011 | PARTIALLY_VERIFIED — identity/source/document reconciliation incomplete. |
| DEP-012 | OPEN — historical provenance gaps remain. |
| DEP-013 | OWNER-APPROVED — administrative topic crosswalk only; individual mapping conflicts remain. |
| DEP-014 | OPEN — founder problem input remains missing. |

No dependency is closed, reclassified or waived by this overview.

## Phase 003 planning boundary

The preliminary objective is to determine what design evidence would be needed if formal entry is later authorized. Planning may identify questions, alternatives, dependencies and proposed validation methods. Until the relevant approvals and entry conditions exist, it must not baseline or assert:

- system architecture, component boundaries or deployment topology;
- database, workflow, API, extension-message or event schemas;
- supported browsers/actions, compatibility promises or technology versions;
- permissions, security controls, threat disposition or privacy design;
- repair algorithm, thresholds, approval lifecycle or outcome guarantees;
- UI flows, visual assets, scaffold or runnable production structure.

Keep candidate designs traceable to requirements and mark all unresolved assumptions, feasibility gaps and decisions for owner review. Preserve the prohibition on unrestricted AI-generated browser code; future automation must use validated structured operations, honor authentication/permission boundaries, obtain appropriate human approval, and verify actual outcomes.

## Conditional section-by-section planning sequence

The supplied Phase 003 planning outline is a proposed sequence. MNR identifiers and subtask mappings remain provisional until reconciled against the verified Handbook and repository task register.

| Part | Focus | Sections |
|---|---|---|
| A | Phase understanding and project context | 1–5 |
| B | Previous-phase verification and entry readiness | 6–10; [Section 10 — Formal Phase 003 Entry Authorization](PART_B_SECTION_10_FORMAL_PHASE_003_ENTRY_AUTHORIZATION.md) |
| C | Requirements and design foundations | 11–15 |
| D | Architecture planning methodology | 16–20 |
| E | Design task inventory and sequencing | 21–25 |
| F | Development environment and Codex strategy | 26–30 |
| G | Individual task planning | Verified tasks only; proposed 22-section task format |
| H | Design validation and quality assurance | 31–35 |
| I | Evidence, risks and traceability | 36–39 |
| J | Phase review, approval and handover | 40–43 |

Work remains section-by-section. This overview does not itself approve that outline or confirm its task count.

## Formal gates

**Current Phase 003 entry decision: NO-GO.** The Phase 002 report identifies missing mandatory documents (`SRS.md`, `MVP_SCOPE.md`, Phase 002 `RISK_REGISTER.md`), pending requirements/traceability review, unapproved MVP, unmet prior-phase criteria, and unresolved dependencies. Phase 003 must not be formally started until its governing entry criteria are satisfied and the owner separately authorizes progression.

Phase 003 exit and Phase 004 readiness will require approved inputs, completed and traceable designs, contract/security/privacy review, actual design validation, documented risks and decisions, genuine evidence/Git references, and explicit owner approval. Drafting this plan meets none of those conditions by itself.

## Status and references

This file is a conditional planning overview, not an approved architecture, formal handover, entry authorization, implementation plan baseline or claim of design completion. See [Part A — Section 1: Lifecycle and Phase 003 Position](PART_A_SECTION_01_LIFECYCLE_AND_POSITION.md), [Part A — Section 2: Complete Phase 003 Description](PART_A_SECTION_02_PHASE_003_DESCRIPTION.md), [Part A — Section 4: Scope and Boundaries](PART_A_SECTION_04_SCOPE_AND_BOUNDARIES.md), and [Part A — Section 5: Expected Deliverables and Success Criteria](PART_A_SECTION_05_DELIVERABLES_AND_SUCCESS_CRITERIA.md). Section 5 is a conditional deliverable inventory; proposed technical artifacts remain absent and unapproved. The supplied Section 3 objectives have not been independently approved or established as a repository baseline. Individual design tasks and execution prompts have not started.
