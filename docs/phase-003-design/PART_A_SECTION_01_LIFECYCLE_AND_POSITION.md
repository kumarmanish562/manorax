# Phase 003 — Plan — Part A, Section 1

## Complete Project Lifecycle and Phase 003 Position

**Status:** DRAFT — conditional planning preparation
**Prepared:** 2026-12-16 (Asia/Calcutta)
**Owner:** Manish
**Phase:** 003 — Design
**Formal phase entry:** NOT MET / NO-GO
**Planning authorization:** preliminary planning preparation authorized by the owner on 2026-12-16

> This section corrects the supplied preliminary draft against current repository evidence. It supports planning only. It does not approve Phase 002 completion, waive dependencies, authorize formal Phase 003 entry, approve architecture, or authorize Phase 004 implementation.

## 1.1 Introduction

MANORAX (provisional name under ADR-0001), full title *Manorax — Intelligent Self-Healing Automation Platform*, is intended to be a local-first browser automation platform. The planned product direction is to record demonstrations, create reusable structured workflows, execute supported tasks deterministically, detect supported failures, propose controlled repairs and verify outcomes. These are planned capabilities, not implemented or validated behavior.

The owner-specified lifecycle assigns Phase 003 to design: translating approved requirements into technical specifications. Phase 003 design work depends on an approved Phase 002 baseline. Because that baseline and formal exit are not established, the present work is readiness-oriented planning only.

## 1.2 Source authority and current readiness

The owner confirmed the complete external Handbook V3.0 PDF as authoritative on 2026-12-14. Its recorded SHA-256, text inspection and limits are in [HANDBOOK_VERIFICATION.md](../phase-001-understand/HANDBOOK_VERIFICATION.md). It remains outside the repository; visual rendering was NOT RUN. The repository's source hierarchy is still proposed, so source conflicts remain visible for owner disposition.

The current [Phase 002 report](../phase-002-plan/PHASE_002_REPORT.md) assesses formal Phase 002 exit as NOT COMPLETE / NO-GO. The [Phase 002 handover](../phase-002-plan/HANDOVER.md) is a draft and explicitly does not authorize Phase 003 progression. Its MNR-005.06 deliverables were committed and pushed in `cb145813d476109d1b8157af0c59dfe07e1e54ae`; a documentation commit is not phase acceptance.

| Input or condition | Current repository status |
|---|---|
| Repository instructions and security policy | Available; apply `AGENTS.md` and `SECURITY.md`. |
| Phase 003 scope supplied by owner | Preliminary planning outline available; task mapping remains to be verified. |
| Handbook V3.0 | Owner-confirmed complete/authoritative; verification details and limits recorded. |
| Phase 002 MNR-005.06 report and handover | Present as conditional drafts; Phase 002 completion NO-GO. |
| PRD | Present as a conditional draft; approval not established. |
| SRS | Required named artifact not located. |
| Requirements traceability | Draft present; MNR-005.04 Gate B pending. |
| MVP and scope baseline | Not frozen or approved. |
| Phase 002 risk-register deliverable | Required named artifact not located; master register is not a substitute. |
| Technical feasibility | Inconclusive; no product implementation or complete experiment evidence established. |
| DEP-001–DEP-014 | See current statuses below; do not replace them with an all-unverified summary. |
| Formal Phase 002 completion | NOT MET / NO-GO. |
| Formal Phase 003 entry authorization | NOT granted. |

## 1.3 Complete project lifecycle

The following sequence is recorded in owner-supplied planning material and the repository lifecycle registry. Its presence does not establish phase completion.

| Phase | Name | Intended responsibility | Status relevant to this section |
|---|---|---|---|
| 000 | Setup & Initialization | Establish project identity, sources, repository and environment foundations. | Blocked; formal acceptance/handover absent. |
| 001 | Understand | Investigate problem, users, alternatives and feasibility. | Incomplete/NO-GO; research and feasibility gaps remain. |
| 002 | Plan | Define requirements, scope, priorities, risks, acceptance and execution plan. | Conditional planning only; formal entry/exit not met. |
| 003 | Design | Translate approved inputs into technical designs and contracts. | Preliminary planning only; formal entry not authorized. |
| 004 | Build | Implement approved designs. | Future phase; not authorized. |
| 005 | Test | Verify functionality, safety, security and quality. | Future phase; no product tests claimed. |
| 006 | Review | Review engineering quality and release readiness. | Future phase. |
| 007 | Deploy | Prepare and verify an authorized release. | Future phase; no deployment authorized. |
| 008 | Automate | Establish approved repeatable engineering operations. | Future phase. |
| 009 | Final Submission | Prepare verified deliverables for a verified applicable program. | Future phase; event rules remain unverified. |

## 1.4 Lifecycle flow and gates

```text
Phase 000 Setup → Phase 001 Understand → Phase 002 Plan
       [formal prior-phase gates and owner decisions]
                         ↓
             Phase 002 exit / Phase 003 entry
               CURRENTLY NOT MET — NO-GO
                         ↓
        Phase 003 Design → Phase 004 Build → Phase 005 Test
              → Phase 006 Review → Phase 007 Deploy
              → Phase 008 Automate → Phase 009 Submission
```

The diagram describes intended order only. Drafting a report, handover or design proposal does not pass either gate.

## 1.5 Phase responsibilities and inherited boundary

Phase 003 may, after formal entry, design how approved product requirements could be realized. It must not convert unverified Phase 001 assumptions into proven capabilities, redefine the MVP, or silently settle Phase 002 conflicts. Any design proposal made during conditional preparation must be labelled provisional and linked to its requirement, source and unresolved evidence.

The current Phase 002 assessment identifies missing `SRS.md`, `MVP_SCOPE.md`, and Phase 002 `RISK_REGISTER.md`; pending traceability review; unapproved requirements and MVP; incomplete dependencies; and no validated technical feasibility conclusion. These are blockers to formal design entry, not grounds to infer a design.

## 1.6 Inherited dependency snapshot

This snapshot reproduces status labels from the current [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md). The register remains authoritative for definitions, evidence, severity, owners and corrective actions.

| ID | Current status | Phase 003 relevance |
|---|---|---|
| DEP-001 | RESOLVED — source identity/authority confirmed | Residual requirement conflicts remain separate. |
| DEP-002 | OPEN | Formal Phase 000 acceptance and approved prior handover missing. |
| DEP-003 | OPEN | Applicable competition event/rules unverified. |
| DEP-004 | IN_PROGRESS | Persistent development environment/compatibility incomplete. |
| DEP-005 | PARTIALLY_VERIFIED | Owner identity/settings and local-main reconciliation remain. |
| DEP-006 | OWNER_VERIFICATION_REQUIRED | Actual project settings/shared-source evidence missing. |
| DEP-007 | BLOCKED | Live GitHub Projects access/configuration unverified. |
| DEP-008 | OPEN | Commercial naming clearance incomplete; project name provisional. |
| DEP-009 | OWNER_APPROVED — scoped | Original owner-authored software contributions only; other rights/publication separate. |
| DEP-010 | OPEN | Brand rights/distribution and accessibility findings unresolved. |
| DEP-011 | PARTIALLY_VERIFIED | Identity/source/document reconciliation incomplete. |
| DEP-012 | OPEN | Historical provenance/model/session evidence gaps remain. |
| DEP-013 | OWNER-APPROVED — administrative crosswalk | Individual task-title conflicts and item mapping gaps remain. |
| DEP-014 | OPEN | Founder problem input absent. |

This summary neither closes nor waives a dependency.

## 1.7 Development environment and operating constraints

The intended environment is Windows, Antigravity IDE, OpenAI Codex Plugin, PowerShell, Git and GitHub. Repository records do not establish all tools/settings as verified or approve installation. Proposed technologies in `docs/master/TECHNOLOGY_STACK.md` do not approve architecture, package versions, compatibility or implementation.

Preserve security and evidence requirements: no credentials/session information/personal data in source or evidence; no unrestricted AI-generated browser code; use validated structured workflows and supported operations; respect authentication and permissions; require suitable human approval for sensitive actions; verify actual outcomes; record actual model/effort only when exposed.

## 1.8 Scope of conditional Phase 003 planning

The owner authorized preliminary Phase 003 planning preparation. Within that boundary, planning may organize verified inputs, enumerate open questions, propose alternative-analysis methods, identify evidence gaps and define future validation. It must not claim formal entry or approve architecture, schema, APIs, data model, component boundaries, permission model, technology selections, security controls, scaffold or production implementation.

Final architecture approval, dependency closure, production development, remote changes, installation and formal phase completion remain outside this authorization.

## 1.9 Proposed planning roadmap

The supplied section-by-section outline is a planning proposal. Its MNR-006, MNR-007 and MNR-008 groups and fourteen design activities must be reconciled with the verified Handbook and current MNR register before adopting individual identifiers or claiming a complete task inventory.

| Part | Focus | Sections |
|---|---|---|
| A | Phase understanding and project context | 1–5 |
| B | Previous-phase verification and entry readiness | 6–10 |
| C | Requirements and design foundations | 11–15 |
| D | Architecture planning methodology | 16–20 |
| E | Design task inventory and sequencing | 21–25 |
| F | Development environment and Codex strategy | 26–30 |
| G | Individual task planning | Verify each task before using the proposed 22-section format. |
| H | Design validation and quality assurance | 31–35 |
| I | Evidence, risks and traceability | 36–39 |
| J | Phase review, approval and handover | 40–43 |

Proceed one section at a time after validating each section against current source records. A proposed sequence is not an approved schedule or a claim that each task is complete.

## 1.10 Phase gates and current decision

### Phase 003 entry

Required conditions include an approved previous-phase handover; accessible verified sources; approved requirements and scope; assessed dependencies, risks and owner decisions; defined acceptance/validation; adequate feasibility/environment evidence; and explicit owner authorization. The repository does not show these conditions satisfied.

**Current decision: NO-GO for formal Phase 003 entry.** Preliminary planning preparation may continue only within the owner's stated scope and repository governance.

### Phase 003 exit and Phase 004 readiness

Future exit evidence must include accepted design tasks, traceable and internally consistent contracts, security/privacy review, actual design validation, documented open risks, genuine evidence and Git references, and explicit owner approval. This section meets none of those exit conditions by itself.

## 1.11 References and limitations

- [Phase 003 planning overview](README.md)
- [Phase 002 completion assessment](../phase-002-plan/PHASE_002_REPORT.md)
- [Phase 002 handover draft](../phase-002-plan/HANDOVER.md)
- [Phase 002 entry criteria](../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md)
- [Inherited dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md)
- [Handbook verification](../phase-001-understand/HANDBOOK_VERIFICATION.md)
- [Phase handover protocol](../master/PHASE_HANDOVER_PROTOCOL.md)

This section was prepared from repository records and the owner-supplied Phase 003 planning material on 2026-12-16. The Handbook PDF was not reopened during this preparation. It is not an independent source audit, design approval, phase handover, or authorization to progress.
