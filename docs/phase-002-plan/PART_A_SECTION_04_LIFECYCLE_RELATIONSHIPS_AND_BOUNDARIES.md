# MANORAX Phase 002 — Plan
## Part A — Phase Understanding and Project Context
### Section 4 — Lifecycle Relationships, Dependencies, and Operational Boundaries

**Document status:** Conditional Phase 002 planning draft; not an approved baseline.
**Authorization:** Planning preparation only (owner authorization dated 2026-12-14).
**As-of date:** 2026-12-14

> Formal Phase 002 entry remains NOT MET / NO-GO. This section describes Phase 002 inputs, outputs, and boundaries. References to Phase 003 are lifecycle relationships and eventual handover conditions only; this document does not prepare or authorize Phase 003.

## 4.1 Purpose and lifecycle position

Phase 002 uses available setup records, research, owner requirements, and feasibility evidence to prepare a reviewable product and development plan. Its outputs may inform later work only after applicable review and approval. A defect or unsupported assumption in planning can propagate into later design, implementation, testing, release, and submission, so conflicts and evidence limits must remain visible.

| Phase | Relationship to Phase 002 |
|---|---|
| 000 — Setup | Incoming: repository governance, environment, source, evidence, and formal acceptance prerequisites. |
| 001 — Understand | Incoming: problem, user, competitor, feasibility, safety, MVP, and handover evidence. |
| 002 — Plan | Current conditional planning scope: requirements, proposed scope, backlog, acceptance, risk, traceability, and evidence planning. |
| 003 — Design | Future recipient of approved requirements and scope, only after formal handover and explicit progression authorization. |
| 004 — Build | Future implementation against approved requirements and design. |
| 005 — Test | Future verification against actual requirements and acceptance criteria. |
| 006 — Review | Future engineering, security, accessibility, and quality review. |
| 007 — Deploy | Future runnable release and installation verification. |
| 008 — Automate | Future repeatable development and release processes. |
| 009 — Final Submission | Future working result and authentic lifecycle evidence. |

These are governance/lifecycle relationships, not a claim that later phases are underway. Later verification may expose genuine requirement defects; any resulting change must be traceable and approved rather than silently rewriting the baseline.

## 4.2 Inputs from Phase 000 and Phase 001

Phase 000 provides source and project governance, environment records, repository/evidence infrastructure, and an accepted setup handover. The repository has relevant artifacts, but existence of an artifact does not equal formal Phase 000 acceptance. DEP-002 remains OPEN and Phase 000 acceptance remains blocked.

Phase 001 is expected to provide the actual problem and user evidence, personal workflow and manual baseline, competitor research, technical feasibility, safety findings, and a reviewed handover. Current records still report founder workflow/baseline and participant findings absent; P-EXP-001–012 NOT RUN; safety 0/70 executed; defects NOT ASSESSED; and human MNR-003.12 Gate B review pending. These inputs are not to be invented or inferred from planning artifacts.

| Input | Current record / planning use |
|---|---|
| Project identity | MANORAX remains provisional under ADR-0001. |
| Handbook V3.0 | Exact source identity/completeness/authority confirmed by owner; continue requirements reconciliation and preserve residual conflicts. |
| Master governance and AGENTS.md | Available repository guidance; follow its phase, evidence, and approval controls. |
| Development environment | DEP-004 IN_PROGRESS; Python 3.14.7 is a candidate, not a compatibility lock or installation authorization. |
| Git/GitHub | DEP-005 PARTIALLY_VERIFIED; read-only live refs were verified, while identity/settings and local-main reconciliation remain open. |
| Project management | DEP-007 BLOCKED for live GitHub Projects; prepare content only if otherwise authorized. |
| Competition | DEP-003 OPEN; the applicable event edition and rules are unverified. |
| Evidence infrastructure | Existing bounded registers can be referenced; historical metadata gaps remain under DEP-012. |
| Formal setup/handover | Phase 000 acceptance and Phase 001 closure/progression remain unmet. |

Use current repository paths and contents when relying on specific records. Do not treat an illustrative directory tree in the supplied material as a verified inventory.

## 4.3 Conditional task boundaries

| Work item (fractional labels are proposed subdivisions) | Permitted planning activity | Boundary |
|---|---|---|
| MNR-004.01 | Draft PRD content | No final product baseline approval. |
| MNR-004.02 | Draft SRS | No final specification approval. |
| MNR-004.03 | Analyze/draft functional requirements | No silent source changes or unapproved requirement changes. |
| MNR-004.04 | Propose measurable NFRs | No unsupported quality commitments or fabricated targets. |
| MNR-004.05 | Draft stories and use cases | No fabricated participant validation. |
| MNR-004.06 | Prepare candidate MVP and freeze-readiness review | No scope freeze. |
| MNR-005.01 | Prepare a provisional dependency-aware backlog | No unsupported schedule, effort, or delivery commitment. |
| MNR-005.02 | Draft proposed milestones/issues | No external creation/configuration without separate authorization. |
| MNR-005.03 | Reconcile risks | No unapproved risk acceptance or closure. |
| MNR-005.04 | Draft traceability relationships | No fabricated design, implementation, test, or Git evidence. |
| MNR-005.05 | Draft observable acceptance criteria | No claim that criteria were executed or passed. |
| MNR-005.06 | Plan evidence capture | No fabricated Codex activity or reconstructed historical metadata. |

The parent work-unit labels MNR-004 and MNR-005 are retained. Fractional labels and their task names are organizational proposals; the owner-approved DEP-013 crosswalk is topic-level and not one-to-one. Preserve historical titles and HRC conflicts.

## 4.4 Requirements-to-later-work traceability

The intended traceability chain is:

`source or user evidence → candidate requirement → use case → proposed backlog item → later design reference → implementation task → acceptance/test → actual evidence and Git reference`

During Phase 002, later design, implementation, test, and commit fields remain planned or unassigned until genuine artifacts exist. Any module mapping or requirement-to-component allocation in the supplied material is conceptual only. Requirements may state the outcome and constraints (for example, approval before changed-locator execution), while detailed APIs, database schemas, workflow schemas, algorithms, module contracts, and UI designs are outside this Phase 002 section.

| Concern | Phase 002 planning concern | Later design/implementation concern (not authorized here) |
|---|---|---|
| Workflow data | Required information and invariants | Concrete schema and persistence model |
| Browser actions | Supported behavior and permissions | Action dispatcher and extension/runtime contracts |
| Execution | Determinism, limits, errors, expected outcomes | Execution architecture and concrete control flow |
| Failure and repair | Eligible conditions, bounded proposal, abstention, approval | Detection and candidate discovery mechanism |
| Verification | Required independent outcome evidence | Artifact verifier implementation |
| Versions and rollback | Required immutability and user outcomes | Storage/version model |
| Monitoring | Required status and sanitized evidence | Events and interface details |

## 4.5 Security, privacy, and AI boundaries

Planning requirements should preserve the repository contract: never expose credentials, session information, or personal data; do not execute unrestricted AI-generated browser code; use validated structured workflows and supported operations; respect authentication and permission boundaries; require appropriate human approval for sensitive operations; and verify actual outcomes. Specific controls must be reconciled with Handbook requirements and later tested. This document does not claim that such controls are implemented or effective.

AI may be considered as an optional aid only where approved requirements permit it. The core workflow must remain deterministic and must not depend on an AI service for mandatory execution. Any AI-produced suggestion must not bypass validation, authorization, or human approval. No model, service, or architecture choice is approved by this section.

## 4.6 Source authority, conflict, and change controls

Use the [Master Source Register](../master/MASTER_SOURCE_REGISTER.md), [requirements register](../phase-001-understand/REQUIREMENTS_REGISTER.md), [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md), HRC records, and owner decision record. Preserve the following identity boundaries:

- BASE-01–BASE-15 are interim administrative labels, not original Handbook/MNR identifiers.
- Handbook FR-01–FR-12 and NFR-01–NFR-07 retain their source meanings.
- The separate owner-supplied FR-001–FR-012 list requires semantic crosswalk; matching numbers do not establish matching meaning.
- MNR-001–MNR-030 are accepted Handbook work-unit labels; fractional tracker labels are organizational subdivisions, not one-to-one source tasks.
- Proposed local KPI, objective, use-case, feature, or entry-criterion identifiers must be labeled administrative proposals.

Where sources conflict, cite both sources, explain impact, retain the conflict, and seek owner clarification before changing an approved requirement. For a future change, record the affected ID and exact prior/proposed wording, source/rationale, product/technical/security/schedule/test impact, actual approval status, evidence reference, and genuine Git reference if one exists. Existing decision/conflict records should be reused rather than duplicated.

## 4.7 Dependency relationships

Use the current dependency register rather than the stale “all open” table in the supplied attachment. Current relevant statuses are:

| Dependency | Recorded state | Phase 002 impact |
|---|---|---|
| DEP-001 | RESOLVED for source identity/authority; residual conflicts tracked separately | Handbook is an available authority; detailed requirements reconciliation remains. |
| DEP-002 | OPEN | Formal Phase 000 acceptance remains a blocker. |
| DEP-003 | OPEN | Competition date/rules/requirements cannot be assumed. |
| DEP-004 | IN_PROGRESS | Environment compatibility/readiness remains incomplete. |
| DEP-005 | PARTIALLY_VERIFIED | Git traceability has limits; no account identity inference. |
| DEP-006 | OWNER_VERIFICATION_REQUIRED | Actual project settings/source access need owner evidence. |
| DEP-007 | BLOCKED | Live GitHub Projects work not established. |
| DEP-008 | OPEN | MANORAX remains provisional; no clearance or commercial deferral. |
| DEP-009 | OWNER_APPROVED, scoped | MIT intent covers original owner-authored software only; third-party/asset rights/publication separate. |
| DEP-010 | OPEN | Brand rights and accessibility issues remain. |
| DEP-011 | PARTIALLY_VERIFIED | Source/documentation integration and remaining conflicts continue. |
| DEP-012 | OPEN | Historical evidence gaps remain; do not reconstruct. |
| DEP-013 | OWNER-APPROVED, administrative crosswalk | Topic-level mapping only; preserve non-equivalence and HRCs. |
| DEP-014 | OPEN; founder input pending | No validated problem/workflow/productivity claim. |

These statuses are inherited from the register and may change only with new evidence and an appropriate record update. Listing a dependency here does not close, waive, or downgrade it.

## 4.8 Phase 002 to future design handover boundary

If Phase 002 is later formally completed, a handover may provide reviewed and approved product objectives, requirements, scope, user interactions, acceptance criteria, traceability, risks, backlog, unresolved decisions, evidence references, and an explicit owner decision. A prepared handover document is not itself acceptance or authorization.

The pasted material proposes P3E-001–P3E-016 and related completion conditions. These labels and conditions are not canonical or approved merely by appearing in the attachment. Reconcile any proposed readiness checklist with `PHASE_HANDOVER_PROTOCOL.md` and the existing Phase 002 entry criteria. No Phase 003 criteria are marked satisfied here, and no Phase 003 work is started or authorized.

## 4.9 Operational risk and boundary review

| Planning risk | Potential consequence | Planning response |
|---|---|---|
| Missing research treated as fact | Unsupported user/problem claims | Label hypotheses; retain evidence gaps. |
| Candidate source treated as approved requirement | Conflicting implementation baseline | Preserve source IDs and record owner decisions. |
| Smoke checks treated as product feasibility | Unrealistic technical commitments | State exact test scope and limitations. |
| Premature MVP freeze | Wrong or unsafe scope | Keep scope provisional pending reconciliation and approval. |
| Optional AI prioritized over core behavior | Unreliable mandatory path | Keep deterministic core as a planning constraint. |
| Repair runs without informed approval | Unexpected browser side effects | Specify blocked-by-default changed-locator behavior. |
| Acceptance is not measurable | Subjective success claims | Require observable expected outcomes. |
| Task IDs are forced into equivalence | Broken historical traceability | Use a semantic crosswalk and retain HRCs. |
| External project changes occur without authorization | Governance breach | Draft content only until separately approved. |
| Drafting is presented as phase completion | Invalid lifecycle state | Preserve gates and actual status. |
| Duplicate registers proliferate | Conflicting status sources | Reuse canonical repository records. |

## 4.10 Section assessment

| Assessment area | Status |
|---|---|
| Lifecycle relationships | Drafted |
| Phase 000/001 inputs and limitations | Carried from current records |
| Conditional task activities and boundaries | Drafted; fractional labels remain proposed subdivisions |
| Requirements-to-later-work traceability | Drafted conceptually; no implementation evidence claimed |
| Security/privacy/AI boundaries | Carried as planning constraints; not verified behavior |
| Source authority and change handling | Drafted; conflicts preserved |
| Dependency statuses | Corrected against the current dependency register |
| Future handover relationship | Drafted as conditional only; no Phase 003 preparation or authorization |
| Formal Phase 002 entry | NOT MET / NO-GO |

**Section 4 status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** No dependencies were closed, no tests or external operations were performed, and no phase progression is claimed.
