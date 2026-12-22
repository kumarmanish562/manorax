# Phase 003 — Plan — Part A, Section 5

## Expected Deliverables and Success Criteria

**Status:** DRAFT — conditional planning; owner review pending
**Prepared:** 2026-12-16 (Asia/Calcutta)
**Formal Phase 003 entry:** NOT MET / NO-GO
**Phase 002:** NOT COMPLETE / NO-GO
**Deliverables:** proposed; no design artifact is approved or represented as created by this section

> This inventory is grounded in the owner-supplied Phase 003 outline and current repository records. Proposed filenames, task-group mappings, acceptance targets and sequencing require reconciliation with the authoritative task/source registers. No architecture, implementation, validation result or phase completion is established here.

## 5.1 Introduction

This section defines a candidate design deliverable set intended to support later implementation of an approved MANORAX MVP. Each deliverable should have a clear purpose, input baseline, owner, dependencies, traceability, validation evidence and approval status. The goal is a coherent set of contracts, not document count for its own sake.

The 17 categories below are supplied planning proposals. Some may be combined or embedded where this preserves clarity and traceability. Their presence in this plan does not mean the files exist, are required by the Handbook, or may be created before formal Phase 003 entry.

## 5.2 Primary deliverable objective

If Phase 003 is formally authorized, produce a coherent, traceable and reviewable design package for the approved MVP. Each design decision must link to an approved requirement, source, feasibility finding, risk/control or documented engineering rationale. Validation must be genuine and scoped; completion requires explicit review and owner approval.

## 5.3 Primary deliverable inventory and current existence check

Inspected `docs/phase-003-design/` on 2026-12-16. Before this Section 5 draft was added, it contained `README.md` and planning sections 1, 2 and 4; Section 3 was not present. At inspection, none of the 16 proposed standalone files listed below (HLD through `HANDOVER.md`) existed in that directory. `docs/decisions/` contains existing project decisions, but no Phase 003 architecture decision is approved. This is a local inventory only; it does not establish remote repository metadata or file history beyond current workspace records.

| No. | Proposed deliverable / filename | Supplied task-group mapping | Proposed classification | Current status |
|---:|---|---|---|---|
| 1 | High-Level Design — `HLD.md` | MNR-006 | Design document | Not present; not started. |
| 2 | Low-Level Design — `LLD.md` | MNR-006 | Design document | Not present; not started. |
| 3 | Integrated System Design — `SYSTEM_DESIGN.md` | MNR-006/007/008 cross-group | Supporting integration document | Not present; mapping proposed. |
| 4 | Database Design — `DATABASE_DESIGN.md` | MNR-007 | Design document | Not present; not started. |
| 5 | REST API Specification — `API_SPECIFICATION.md` | MNR-007 | Design document, if API need confirmed | Not present; API need unresolved. |
| 6 | Machine-readable API contract — `openapi.yaml` | MNR-007 | Conditional machine-readable contract | Not present; depends on approved API. |
| 7 | Workflow schema — `workflow.schema.json` | MNR-006 | Machine-readable contract | Not present; schema unapproved. |
| 8 | Recorder Design — `RECORDER_DESIGN.md` | MNR-006 | Design document | Not present; feasibility/support unresolved. |
| 9 | Execution Engine Design — `EXECUTION_ENGINE_DESIGN.md` | MNR-006 | Design document | Not present; execution contracts unresolved. |
| 10 | Healing Engine Design — `HEALING_ENGINE_DESIGN.md` | MNR-006 | Design document | Not present; eligibility/approval unresolved. |
| 11 | Validation Engine Design — `VALIDATION_ENGINE_DESIGN.md` | MNR-006/007 cross-group | Design document | Not present; outcome oracles unresolved. |
| 12 | Threat Model — `THREAT_MODEL.md` | MNR-007 | Security design | Not present; no threat review claimed. |
| 13 | UI/UX Specification — `UI_UX_SPECIFICATION.md` | MNR-008 | Design document | Not present; journeys/MVP unapproved. |
| 14 | Design System — `DESIGN_SYSTEM.md` | MNR-008 | Design document | Not present; brand/accessibility review incomplete. |
| 15 | Architecture Decision Records — `docs/decisions/` | Cross-group | Governance records | Directory has existing project ADRs; no Phase 003 ADR approved. |
| 16 | Phase 003 Report — `PHASE_003_REPORT.md` | Phase governance; no verified MNR mapping | Governance/handover | Not present. |
| 17 | Phase 004 Handover — `HANDOVER.md` | Phase governance; no verified MNR mapping | Handover | Not present. |

The MNR labels reproduce the supplied administrative task groups; individual task IDs, ownership, and requiredness must be verified before execution. The proposed 17 categories are not necessarily 17 files: diagrams and supporting contracts may be embedded if readable, reviewable and traceable.

## 5.4 Deliverable classifications

| Type | Meaning | Example |
|---|---|---|
| Primary design | Main technical decision/specification subject to review | HLD, LLD, database/API design. |
| Supporting | Explains a cross-cutting relationship or decision | Integrated system design, diagrams, ADR. |
| Machine-readable | Structured contract that can be validated deterministically | OpenAPI or workflow schema, only after approval. |
| Evidence | Captures actual authoring, review and validation activity | Validation report, sanitized review record. |
| Conditional | Required only if a need/decision is confirmed | API contract, database design, scaffolding record. |
| Governance | Tracks scope, approvals, risk, traceability and gates | Phase report, ADRs, handover. |
| Handover | Transfers accepted design inputs and open issues to the next phase | Phase 004 handover after phase exit approval. |

Use the existing evidence registers and documentation standards; do not create duplicate administrative files without a documented need.

## 5.5 Deliverable 01 — High-Level Design

**Proposed file:** `HLD.md` · **Supplied group:** MNR-006 · **Status:** absent/not started.

Purpose: describe system context, boundaries, logical components, communication/data movement, trust boundaries, deployment assumptions and alternatives based on approved requirements. Candidate diagrams: context, logical components, deployment, high-level data flow and trust boundaries. Acceptance should require coverage of every approved architectural requirement and justified consequential decisions, with no unresolved blocking contradiction at approval. Validate cross-document consistency and alternatives; capture reviewer findings and owner decision. Depends on approved PRD/SRS/MVP, feasibility, environment and risk inputs. No architecture selection or 100% denominator is established now.

## 5.6 Deliverable 02 — Low-Level Design

**Proposed file:** `LLD.md` · **Supplied group:** MNR-006 · **Status:** absent/not started.

Purpose: define implementable responsibilities and interfaces for approved logical components. Expected contents include inputs/outputs, dependencies, error behavior, state, permissions, data handling, limits and planned tests. Acceptance: every approved component and interface is covered or explicitly dispositioned; internal behavior is consistent with HLD and contracts. Validate by traceability review, interface/sequence walkthroughs and contradiction checks. Depends on accepted HLD and requirements; component boundaries are not selected here.

## 5.7 Deliverable 03 — Integrated System Design

**Proposed file:** `SYSTEM_DESIGN.md` · **Supplied groups:** MNR-006/007/008 cross-group; mapping requires verification · **Status:** absent/not started.

Purpose: provide one navigable view of approved subsystem contracts and user-visible lifecycle. Expected contents: source baseline, component interactions, primary flows, error/approval paths, data ownership, cross-links to detailed documents and open decisions. Acceptance: all approved end-to-end flows have consistent source/contract references and unresolved conflicts are explicit. Validate by end-to-end walkthrough across architecture, schemas, API, state machines and UI. This file must not duplicate or silently override detailed contracts.

## 5.8 Deliverable 04 — Database Design

**Proposed file:** `DATABASE_DESIGN.md` · **Supplied group:** MNR-007 · **Status:** absent/not started.

Purpose: define only the approved persistent data needs. Candidate contents: entities, ER diagram, identifiers, relationships, constraints, data dictionary, lifecycle, retention/deletion, access, migrations and integrity. Acceptance: each persisted field has a justified source/need, sensitive data minimized, and constraints map to approved requirements. Validate schemas/relationships and threat/privacy consistency. Engine selection and actual database implementation remain unapproved; depends on approved persistence needs and privacy/security inputs.

## 5.9 Deliverable 05 — REST API Specification

**Proposed file:** `API_SPECIFICATION.md` · **Supplied group:** MNR-007 · **Status:** absent/not started; API need unverified.

Purpose: document interfaces only if architecture/requirements show an API is needed. Candidate contents: operations, request/response schemas, authentication/authorization, validation, errors, idempotency, versioning, bounds and data minimization. Acceptance: every operation maps to an approved use case/requirement and has explicit permission/error behavior. Validate against workflow/state/data contracts. No endpoint or REST architecture is selected.

## 5.10 Deliverable 06 — OpenAPI Contract

**Proposed file:** `openapi.yaml` · **Supplied group:** MNR-007 · **Status:** absent/not started; conditional on approved API.

Purpose: machine-readable representation of an approved API. Expected contents: operation IDs, schemas, security declarations, errors and version metadata. Acceptance: syntactically valid, consistent with the human-readable API spec and contains no undocumented operation. Validation may use an approved parser/linter only after tool selection and authorization. No API dependency installation is authorized by this plan.

## 5.11 Deliverable 07 — Workflow JSON Schema

**Proposed file:** `workflow.schema.json` · **Supplied group:** MNR-006 · **Status:** absent/not started.

Purpose: specify a versioned, validated representation for approved supported workflows. Candidate contents: metadata/version, allowlisted action types, parameter constraints, locator/data rules, expected outcomes and unknown-field behavior. Acceptance: valid examples pass, invalid/unsafe examples fail closed, and each field maps to approved requirements. Validate with representative synthetic positive/negative fixtures once permitted. Schema semantics and format remain undecided.

## 5.12 Deliverable 08 — Browser Recorder Design

**Proposed file:** `RECORDER_DESIGN.md` · **Supplied group:** MNR-006 · **Status:** absent/not started.

Purpose: define consented capture boundaries for verified supported browser events. Candidate contents: lifecycle, origin/context, event normalization, sensitive-field filtering, permissions, unsupported events, error handling and provenance. Acceptance: each approved capture event has defined input/output and privacy rules; unsupported/ambiguous events stop or are excluded. Validate by mapping requirements and feasibility evidence. No recorder, browser support promise or event capture is implemented here.

## 5.13 Deliverable 09 — Execution Engine Design

**Proposed file:** `EXECUTION_ENGINE_DESIGN.md` · **Supplied group:** MNR-006 · **Status:** absent/not started.

Purpose: specify deterministic execution for approved structured actions. Candidate contents: preconditions, dispatch, permission checks, run/step states, timeouts/retries/cancellation/resource bounds and failure reporting. Acceptance: every supported action has defined success/failure behavior and no path bypasses validation/authorization. Validate contracts against schema, security and state models. No runtime design is selected or tested.

## 5.14 Deliverable 10 — Self-Healing Engine Design

**Proposed file:** `HEALING_ENGINE_DESIGN.md` · **Supplied group:** MNR-006 · **Status:** absent/not started.

Purpose: specify a bounded repair proposal flow for approved eligible failures. Candidate contents: failure eligibility, candidate provenance/discovery, ranking/abstention, explanation, approval binding, retries, persistence and rollback relationship. Acceptance: disallowed, ambiguous and unrelated failures are rejected; sensitive side effects cannot proceed without required authorization. Validate negative cases and state/security consistency when authorized. No algorithm/score/threshold is approved.

## 5.15 Deliverable 11 — Outcome Validation Design

**Proposed file:** `VALIDATION_ENGINE_DESIGN.md` · **Supplied group:** MNR-006 or cross-group (verify mapping) · **Status:** absent/not started.

Purpose: specify independent user-goal oracles. Candidate contents: expected result, freshness/provenance, artifact/data/state checks, false-positive handling and terminal status. Acceptance: action completion alone cannot produce verified success, and each approved goal has observable pass/fail/unknown behavior. Validate using synthetic fixtures and independent expected results when permitted. No validator exists or has been run.

## 5.16 Deliverable 12 — Threat Model

**Proposed file:** `THREAT_MODEL.md` · **Supplied group:** MNR-007 · **Status:** absent/not started.

Purpose: map assets, actors, trust boundaries, threats, abuse cases and controls. Candidate concerns include page/prompt injection, origins, imports, local service exposure, secrets, permissions, resource exhaustion, approval tampering and evidence leakage. Acceptance: each approved high-impact threat maps to a requirement/control and validation method or explicit risk disposition. Validate through security review and traceability, not prose presence alone. This does not certify security.

## 5.17 Deliverable 13 — UI/UX Specification

**Proposed file:** `UI_UX_SPECIFICATION.md` · **Supplied group:** MNR-008 · **Status:** absent/not started.

Purpose: define interactions for approved user journeys, states and outcomes. Candidate eight screens preserved from owner material: Dashboard, Workflow Studio, Browser Recorder, Execution Monitor, Healing Centre, Version History, Security Centre and Settings. Expected contents: navigation, states, errors, accessibility, permission/approval explanations and outcome distinctions. Acceptance: every approved journey/state has a traceable design; eight-screen inventory does not automatically make every screen an MVP requirement. Validate against approved stories/use cases, API/state contracts and accessibility criteria.

## 5.18 Deliverable 14 — Design System

**Proposed file:** `DESIGN_SYSTEM.md` · **Supplied group:** MNR-008 · **Status:** absent/not started.

Purpose: define approved visual/interaction tokens and reusable design conventions. Candidate contents: typography, colors, status semantics, components, keyboard/focus behavior and accessibility. Acceptance: tokens/components used consistently and meet approved requirements. Validate contrast/accessibility and brand rights when applicable. Existing name/assets remain subject to recorded limits; no visual system is approved.

## 5.19 Deliverable 15 — Architecture Decision Records

**Proposed location:** `docs/decisions/` · **Task mapping:** cross-group; not a separate supplied task ID · **Status:** directory exists; no Phase 003 architecture ADR approved.

Purpose: preserve consequential decisions with context, status, alternatives, rationale, consequences, dependencies and owner approval. Use existing ADR template/conventions. Acceptance: each consequential selected decision has one traceable record; proposals remain proposed and superseded decisions retain history. Validate links and decision consistency. Do not create ADRs to imply decisions that were not approved.

## 5.20 Deliverable 16 — Phase 003 Completion Report

**Proposed file:** `PHASE_003_REPORT.md` · **Phase governance; no verified MNR mapping** · **Status:** absent.

Purpose: report actual task outcomes and phase exit assessment. Must list evidence-backed completed/incomplete tasks, artifacts, approvals, validation, failures, risks, dependencies, Codex metadata and genuine Git references. Acceptance: report conclusions follow repository evidence and distinguish draft/design/implemented/tested/verified states. Validate against `PHASE_HANDOVER_PROTOCOL.md`. Cannot be truthfully complete before Phase 003 work and review exist.

## 5.21 Deliverable 17 — Phase 004 Handover

**Proposed file:** Phase 003 `HANDOVER.md` · **Phase governance; no verified MNR mapping** · **Status:** absent.

Purpose: transfer only approved design baselines and genuine evidence to a separately authorized Phase 004. Include accepted design artifacts, traceability, open decisions, dependencies, risks, constraints, validation, approvals and Git references. Acceptance: all required fields in handover protocol are evidence-backed and owner authorizes next phase. Validate artifact paths and phase-entry conditions. Drafting a handover never authorizes Phase 004.

## 5.22 Supporting technical artifacts

Candidate supporting artifacts include decision/context logs, data dictionaries, interface examples, test vectors, diagrams, assumptions/open-question registers and traceability rows. Embed them in primary files when clear; create standalone files only when ownership, maintenance or validation benefits justify them. Any new filename/status/path remains a proposal until approved.

## 5.23 Required architecture diagrams

| Diagram | Purpose | Acceptance/validation concept |
|---|---|---|
| System context | Actors, system boundary, external dependencies | Every boundary links to approved requirements; no unapproved service assumed. |
| Component | Logical responsibilities and interfaces | Aligns with HLD/LLD and avoids implying separate deployments. |
| Deployment | Runtime placement and trust zones | Matches verified environment and approved deployment constraints. |
| Data flow | Data movement, storage and external transfer | Sensitive flows, purpose and authorization are explicit. |
| Trust boundary | Security-sensitive crossings | Each boundary has a traced control and review method. |

Diagram format/tooling is not chosen. A diagram is not proof of runtime behavior.

## 5.24 Execution and repair state-machine deliverables

Candidate state diagrams/specifications should cover approved lifecycle states, guards, invalid transitions, errors, cancellation, approvals, retry/abstention and terminal outcomes. Acceptance requires traceability to approved behavior and consistency with API/UI/workflow contracts. State names and transition graph remain unapproved; no state-machine code/test is claimed.

## 5.25 Permission and authorization deliverables

Candidate artifacts may define actor, origin/action permission, sensitivity classification, approval context/binding, expiry, revocation, audit and fail-closed behavior. Acceptance: every approved sensitive action has an explicit permission/approval rule and negative validation path. Validate by threat/state/flow review and later authorized security tests. No permission implementation or approval contract exists.

## 5.26 Workflow versioning and rollback deliverables

Specify identity, immutable revision history, change provenance, repaired/manual origin, approval references, restore behavior and limits. Acceptance: restoration identifies the exact prior version and never claims to reverse external effects. Validate schema/database/state consistency and authorization. Retention and migration decisions remain open.

## 5.27 UI wireframe deliverables

Wireframes may cover the eight candidate screens, navigation, empty/error/loading states, authorization prompts and outcome status. Each screen/state must trace to approved journeys and MVP requirements. Validate content and accessibility review; approval is owner/reviewer decision. No wireframe file currently exists.

## 5.28 High-fidelity UI design deliverables

High-fidelity designs may be prepared only after approved wireframes, visual system inputs and applicable accessibility/brand decisions. Validate consistency, keyboard/focus/status semantics, contrast and interaction states. These designs do not constitute frontend implementation or user research.

## 5.29 Frontend architecture deliverables

If supported by approved architecture, define component responsibilities, state ownership, API bindings, permission/approval presentation and error/outcome rendering. Acceptance requires mapping every approved view interaction and API/state contract without adding scope. Validate architecture consistency. Proposed React/TypeScript stack is not an approved choice.

## 5.30 Conditional technical scaffolding deliverables

Any scaffold requires formal Phase 003 entry, approved architecture and stack, verified environment, explicit file/package scope, separate owner authorization, security review, rollback plan and actual bootstrap validation. Record changed paths, commands, results and limitations. **Current status: not authorized.** No scaffold or package install is part of this deliverables plan.

## 5.31 Proposed repository structure

Existing verified structure currently includes `docs/phase-003-design/README.md` and the conditional Part A drafts for Sections 1, 2 and 4. No design subdirectories or proposed technical deliverables exist in the inspected Phase 003 directory.

Possible future organization, subject to approval:

```text
docs/phase-003-design/
  README.md
  PART_A_SECTION_01_LIFECYCLE_AND_POSITION.md
  PART_A_SECTION_02_PHASE_003_DESCRIPTION.md
  PART_A_SECTION_03_DESIGN_OBJECTIVES.md       # proposed; not present
  PART_A_SECTION_04_SCOPE_AND_BOUNDARIES.md
  PART_A_SECTION_05_DELIVERABLES_AND_SUCCESS_CRITERIA.md # proposed by this task
  architecture/                                 # proposed
    HLD.md
    LLD.md
    SYSTEM_DESIGN.md
  contracts/                                    # proposed
    workflow.schema.json
    openapi.yaml
  components/                                   # proposed
    RECORDER_DESIGN.md
    EXECUTION_ENGINE_DESIGN.md
    HEALING_ENGINE_DESIGN.md
    VALIDATION_ENGINE_DESIGN.md
  data/DATABASE_DESIGN.md                       # proposed
  security/THREAT_MODEL.md                      # proposed
  ux/                                           # proposed
    UI_UX_SPECIFICATION.md
    DESIGN_SYSTEM.md
  PHASE_003_REPORT.md                           # proposed
  HANDOVER.md                                   # proposed
```

This is an organizational recommendation only. Do not create directories/files from this tree without the applicable authorization. Existing `docs/decisions/` is outside the proposed Phase 003 subtree and remains governed by repository conventions.

## 5.32 Deliverable-to-task mapping

| Deliverable | Supplied activity/group | Mapping status |
|---|---|---|
| HLD | MNR-006 high-level architecture | Supplied mapping; verify against authoritative task register. |
| LLD | MNR-006 low-level component design | Supplied mapping; verify. |
| SYSTEM_DESIGN | MNR-006/007/008 integration | Proposed cross-group mapping; no source task ID established. |
| DATABASE_DESIGN | MNR-007 database schema/ERD | Supplied mapping; verify. |
| API_SPECIFICATION / openapi.yaml | MNR-007 REST API | Supplied mapping; API need conditional. |
| workflow.schema.json | MNR-006 workflow schema | Supplied mapping; verify. |
| RECORDER_DESIGN | MNR-006 recorder events | Supplied mapping; verify. |
| EXECUTION_ENGINE_DESIGN | MNR-006 execution engine | Supplied mapping; verify. |
| HEALING_ENGINE_DESIGN | MNR-006 repair design | Supplied mapping; verify. |
| VALIDATION_ENGINE_DESIGN | Supplied design activity/cross-cutting objective | Exact MNR mapping not verified. |
| THREAT_MODEL | MNR-007 threat/permission design | Supplied mapping; verify. |
| UI_UX_SPECIFICATION / DESIGN_SYSTEM | MNR-008 UI/UX and design system proposal | Supplied group, exact task mapping unverified. |
| ADRs | Cross-cutting | Governance records, not a verified separate MNR task. |
| PHASE_003_REPORT / HANDOVER | Phase governance | No individual MNR mapping assigned here. |

The fourteen activity inventory in Section 4 remains preserved; no new task identifiers are created.

## 5.33 Deliverable dependency matrix

| Deliverable | Key prerequisites | Downstream relationship |
|---|---|---|
| HLD | Approved requirements/MVP, feasibility, environment, risks | LLD, SYSTEM_DESIGN, contracts, ADRs. |
| LLD | Accepted HLD, approved interfaces/constraints | Component contracts and Phase 004 handover. |
| SYSTEM_DESIGN | Reviewed HLD/LLD and domain documents | Integrated review and handover. |
| DATABASE_DESIGN | Approved persistence requirements, privacy/security | API, versioning, audit and data contracts. |
| API_SPEC/openapi | Confirmed API need, HLD, auth and data contracts | Frontend and service integration design. |
| Workflow schema | Approved operations, recorder/executor and data rules | Recorder, execution, import validation and persistence. |
| Recorder design | Feasibility, browser scope, consent/privacy, schema | Workflow generation and validation. |
| Execution design | Schema, supported actions, permissions, state/oracle | Failure classification, repair, monitor UI. |
| Healing design | Failure taxonomy, permissions, outcome rules, versioning | Approval flow, execution retry and validation. |
| Validation design | Approved goals/oracles, artifact/data policy | Execution success status and acceptance. |
| Threat model | Approved system boundaries/data flows | Security controls, API, permissions and validation. |
| UI/UX / design system | Approved personas/journeys, requirements, contracts | Frontend architecture and usability review. |
| ADRs | Actual consequential decision and alternatives | All affected deliverables; update traceability. |
| Report/handover | Actual task evidence, review, Git refs, approvals | Separate Phase 004 entry decision. |

All prerequisites are conditional; the current repository lacks formal Phase 003 entry.

## 5.34 Proposed artifact creation sequence

Candidate sequence: (1) verify prior-phase/source inputs; (2) approve requirements/MVP and task mappings; (3) establish design constraints/risks; (4) evaluate architecture alternatives; (5) approve HLD; (6) detail component, workflow, recorder and execution contracts; (7) integrate failure/repair/outcome/security/state/data/API decisions; (8) design approved UI flows; (9) perform consistency/security/traceability validation; (10) prepare report/handover and request owner review. This is not an approved schedule or permission to execute.

## 5.35 Deliverable quality standards

Every eventual artifact should state purpose, version/status, authoritative inputs, owner/task mapping, assumptions, exclusions, dependencies, traceability, rationale, alternatives, risks, validation method/results, reviewers/approvals and Git reference or `none`. Use accessible language/diagrams, consistent terminology, stable IDs from governing registers, relative links that resolve, sanitized evidence and no unsupported precision. Distinguish draft, proposed, approved, implemented, tested and verified.

## 5.36 Proposed artifact lifecycle

Lifecycle: proposed need → authorized draft → source/traceability review → technical validation → owner/required reviewer decision → approved baseline/version → controlled change/supersession → handover. Record actual dates, review results and status. A generated file does not automatically move to review, approval or completion. Preserve superseded versions and decision history according to repository rules.

## 5.37 Requirements traceability deliverables

Use the existing requirements baseline, Handbook register, MNR crosswalk and Phase 002 RTM. Do not create a replacement ID scheme. Future mappings should link approved source requirement → design artifact/section → validation method/test → actual evidence/result. Preserve separate FR/NFR namespaces and all HRC records until approved reconciliation. Current RTM remains a draft and is not an approved design denominator.

## 5.38 Design validation deliverables

Potential records: design review checklist, contract/schema checks, diagram consistency, state transition analysis, threat/control traceability, privacy/data flow review and approved synthetic examples. Record exact artifacts/version, command or method, result, failures, reviewer and limitations. No design validation has been performed in this Section 5 task; product tests are not substituted by document checks.

## 5.39 Codex Evidence Pack deliverables

Reuse existing `evidence/` indexes/registers and policy. Future task records should include prompt reference, actual model/effort when exposed, capabilities actually used, files/commands, output/validation, approval, limitations and genuine commit SHA or `none`. Sanitize secrets/personal data. No historical metadata should be reconstructed, and no Codex usage recommendation should be reported as actual use.

## 5.40 Architecture review deliverables

If architecture is formally developed, provide a review-ready decision set: source/requirement traceability, alternatives, constraints, threat/trust boundaries, feasibility, operational/data consequences, open issues and recorded reviewer/owner outcome. Acceptance requires closure or explicit disposition of blocking contradictions. A review checklist or diagram alone does not equal approval.

## 5.41 Consolidated Phase 003 success criteria — proposed

Potential success requires: authorized Phase 003 entry; approved inputs; source/task mappings reconciled; each required design artifact exists and is approved; consistency across architecture/contracts/UI/security; all approved requirements trace to design and validation; risks/dependencies dispositioned or explicitly accepted by authorized owner; actual design validation and failures recorded; evidence and Git provenance complete; and owner approves Phase 003 report/handover. None is currently satisfied as a Phase 003 result.

Any numerical target (including “100%” coverage) needs a defined approved denominator and owner acceptance. Do not use numerical completeness claims before that baseline exists.

## 5.42 Deliverable acceptance gates — proposal

| Gate | Proposed review focus | Current status |
|---|---|---|
| Inputs/source | Authority, versions, requirements and prior handover | Not satisfied for formal phase entry. |
| Per-document review | Contents, traceability, consistency, risk and evidence | Not started for design artifacts. |
| Machine-readable contract | Syntax and semantic validation against approved behavior | NOT RUN; contracts absent. |
| Cross-artifact review | Integrated consistency and security/privacy | NOT RUN. |
| Owner approval | Decisions and scope boundaries | Pending; no design baseline. |
| Phase exit/handover | Genuine completion evidence and next-phase authorization | Not reached. |

These are proposed internal checkpoints, not original Handbook gate IDs or substitutes for the phase handover protocol.

## 5.43 Proposed day-wise deliverable strategy

The owner-supplied “Days 6–8” duration is an unverified planning estimate, not an approved schedule or capacity commitment. If later validated, time allocation must follow actual prerequisites, task estimates and owner capacity. Do not promise all 17 categories within a duration without evidence. Replan after formal entry and scope approval; preserve time for review, security, validation and corrections.

## 5.44 Phase 004 implementation readiness criteria

Before requesting Phase 004 entry, verify the governing protocol and actual approval for prior-phase handover, approved MVP/requirements, adequate feasibility/environment, accepted design documents/contracts, security/privacy/permission review, resolved or accepted risks, traceability, actual design validation, documented open limitations, genuine Codex/Git evidence and explicit owner authorization. Scaffolding or dependency installation requires its own applicable approval. This list is a planning check, not permission to enter Phase 004.

## 5.45 Deliverable-related risks

| Risk | Effect | Proposed response |
|---|---|---|
| Invented/unapproved filenames or task mapping | False completeness | Verify source register; label proposals. |
| Missing SRS/MVP/risk baseline | Design based on wrong scope | Preserve Phase 002 NO-GO. |
| Excessive document duplication | Conflicting specs | Keep one source per contract and use links/embedded diagrams where useful. |
| Acceptance target without denominator | False pass | Define and approve denominator before measurement. |
| Diagrams mistaken for decisions | Premature architecture | Record decision status and approval separately. |
| Machine-readable contract selected too early | Lock-in/rework | Wait for approved behavior and architecture. |
| Evidence too sensitive or incomplete | Privacy/integrity risk | Minimize, sanitize, access-control and preserve limitations. |
| Schedule overcommitment | Unvalidated/incomplete design | Base estimates on owner capacity and prerequisites. |
| Scaffold mixed with design | Unauthorized implementation | Separate exact scope and owner gate. |

These are candidate risks, not new canonical risk-register entries.

## 5.46 Inherited dependency preservation

Use `docs/phase-001-understand/DEPENDENCY_REGISTER.md`; do not replace it with the attachment’s claim that all dependencies are unverified. Current status labels: DEP-001 RESOLVED (source identity/authority only); DEP-002 OPEN; DEP-003 OPEN; DEP-004 IN_PROGRESS; DEP-005 PARTIALLY_VERIFIED; DEP-006 OWNER_VERIFICATION_REQUIRED; DEP-007 BLOCKED; DEP-008 OPEN; DEP-009 OWNER_APPROVED within limited original-owner-contribution scope; DEP-010 OPEN; DEP-011 PARTIALLY_VERIFIED; DEP-012 OPEN; DEP-013 OWNER-APPROVED administrative crosswalk with individual conflicts open; DEP-014 OPEN. No status is changed by this section.

## 5.47 Phase 003 definition-of-done checklist — proposed

- [ ] Formal Phase 003 entry authorized under the governing protocol.
- [ ] Required prior-phase artifacts and owner decisions verified.
- [ ] SRS, approved requirements/MVP, risk and acceptance baseline established.
- [ ] MNR-006/007/008 task mapping and deliverable inventory reconciled with authoritative source.
- [ ] Required artifacts exist at approved paths with source/version/status metadata.
- [ ] Design decisions and alternatives reviewed; ADRs reflect real decisions.
- [ ] Contracts, schemas, states, permissions and UI are consistent and traceable.
- [ ] Security/privacy review and actual validation evidence are recorded.
- [ ] Failures, limitations, risks and dependency dispositions are explicit.
- [ ] Codex/model/capability and Git evidence are authentic; unavailable values are marked.
- [ ] Phase report and handover are evidence-backed and owner-approved.
- [ ] Separate Phase 004 entry authorization recorded.

Current result: none of these checks is established as a completed Phase 003 result; formal entry remains NO-GO.

## 5.48 Section 5 completion assessment

| Assessment item | Result |
|---|---|
| Seventeen supplied deliverable categories preserved | Yes, as proposals. |
| Purpose, content, mapping, dependencies, acceptance/validation, evidence/approval boundary | Defined at planning level; not approved. |
| Technical diagrams/contracts/supporting artifacts | Inventoried as candidates; not present/created. |
| Eight-screen UI inventory | Preserved as design candidate; MVP inclusion unapproved. |
| Proposed repository structure and sequencing | Documented; not created or approved. |
| Existing source and dependency status | Reconciled to repository references; no status changed. |
| Actual Phase 003 design artifacts/validation | None claimed; design validation NOT RUN. |
| Phase 002 completion / Phase 003 entry | Phase 002 NO-GO; Phase 003 entry NOT MET. |
| Formal owner approval of scope/deliverables | Pending. |

**Disposition:** Section 5 draft prepared for review. The current directory inventory was locally inspected; proposed design deliverable files were not created. This section does not authorize architecture, scaffolding, Phase 003 execution or Phase 004.

### Continuation prompt — Part B, Section 6

```text
Proceed with MANORAX Phase 003 — Design.

Prepare Part B — Section 6: Source Authority and Documentation Hierarchy.

Perform read-only inspection of current repository sources and Git state. Verify the Handbook V3.0 record and its stated limitations; inspect AGENTS.md, the Phase 002 report/handover, PRD, required SRS, MVP, RTM, backlog, risk and acceptance records, technical feasibility, ADRs, dependency register, and environment restrictions. Distinguish files present from approved, validated, implemented or complete artifacts. Do not claim access to external GitHub state unless actually checked.

Preserve current DEP-001–DEP-014 statuses, conflicts, evidence gaps, provisional requirements/MVP and Phase 002 NO-GO. Do not modify repository files during Section 6, finalize architecture, start individual design tasks, install dependencies, scaffold software, or authorize Phase 003/004.

Report the actual source inventory, authority and hierarchy status, document/version evidence, approval status, evidence reliability, conflicts, missing inputs and source-verification checklist. Where a source was not opened, say so. End with the exact continuation prompt for Section 7 — Phase 000 and Phase 001 Inherited Evidence.
```

## References

- [Phase 003 overview](README.md)
- [Part A, Section 1 — lifecycle and position](PART_A_SECTION_01_LIFECYCLE_AND_POSITION.md)
- [Part A, Section 2 — Phase 003 description](PART_A_SECTION_02_PHASE_003_DESCRIPTION.md)
- [Part A, Section 4 — scope and boundaries](PART_A_SECTION_04_SCOPE_AND_BOUNDARIES.md)
- [Phase 002 completion assessment](../phase-002-plan/PHASE_002_REPORT.md)
- [Phase 002 handover draft](../phase-002-plan/HANDOVER.md)
- [Dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md)
- [Handbook verification](../phase-001-understand/HANDBOOK_VERIFICATION.md)
- [Technology stack status](../master/TECHNOLOGY_STACK.md)
- [Phase handover protocol](../master/PHASE_HANDOVER_PROTOCOL.md)
