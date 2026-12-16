# MANORAX — Conditional Product and Development Backlog

**Task:** MNR-005.01 — Complete 30-Day Development Backlog
**Phase:** 002 — Plan (conditional planning only)
**Status:** DRAFT — owner review pending; not a schedule baseline
**Version:** 0.1.0-draft
**As of:** 2026-12-16
**Repository baseline inspected:** `dev`, `eeea29fdd9bd0c7fbcd5ac8a4e19f76b22b3aa7a`

> This document is a planning proposal. Formal Phase 002 entry remains NOT MET / NO-GO. The MVP scope is not frozen, requirements are not formally approved, Phase 000/001 work remains incomplete, and no production implementation is authorized by this backlog. Proposed work-package IDs and estimates below are administrative planning labels, not original Handbook MNR IDs, verified GitHub issues, completed work, or owner commitments.

## 1. Purpose and planning authority

This backlog translates candidate product scope into phase-organized engineering, validation, documentation, governance, and evidence work. It preserves the distinction between product priority and execution urgency, and between the original lifecycle allocation and an evidence-based forecast of remaining work.

The owner-confirmed Handbook V3.0 source and MNR-001–MNR-030 work-unit labels are recorded in the repository. Fractional task labels are organizational subdivisions under the accepted topic-level crosswalk; they are not one-to-one Handbook IDs. Use the canonical work-unit and SET registers for source identifiers and actual task states. This document does not replace those registers or silently reconcile conflicting task titles.

The backlog is conditional on the phase gates in [PHASE_HANDOVER_PROTOCOL.md](../master/PHASE_HANDOVER_PROTOCOL.md). Conditional planning authorization is not formal Phase 002 entry or authorization to execute Phase 003–009 work.

## 2. Current inputs and limitations

| Input | Repository state and backlog treatment |
|---|---|
| Handbook V3.0 | External PDF identity/completeness/authority was owner-confirmed on 2026-12-14; verification scope and residual conflicts are in [HANDBOOK_VERIFICATION.md](../phase-001-understand/HANDBOOK_VERIFICATION.md). |
| Original MNR work units | MNR-001–MNR-030 are owner-approved project work-unit labels. Preserve the source register and the approved topic-level fractional mapping; do not claim every proposed WP is a Handbook task. |
| Phase 000 | Formal acceptance is unresolved; BLK-01–BLK-13 and SET-001–SET-015 retain their recorded states. Remaining effort is not estimated here. |
| Phase 001 | PLANNED / NO-GO. The founder problem/workflow and manual baseline are not established; P-EXP-001–012 are NOT RUN; 0/70 planned safety cases executed; feasibility remains conditional/inconclusive. |
| Phase 002 product inputs | PRD, FR/NFR material, use cases, stories, and MVP scope are drafts. `SRS.md` is absent. Requirements namespaces and inventories remain unreconciled; MNR-004.06 Gate B is pending. |
| GitHub work items | The local issue register reports no verified live issue rows or milestones in its dated check. Refresh and verify before any separately authorized external write. |
| Competition rules | DEP-003 remains open; the applicable edition, deadline, eligibility, rubric, and deliverables are not verified. |
| Technology | `TECHNOLOGY_STACK.md` is a proposed stack/status record, not architecture approval, installation evidence, or compatibility validation. |

Current dependency statuses are maintained in [DEPENDENCY_REGISTER.md](../phase-001-understand/DEPENDENCY_REGISTER.md), not copied from stale task-brief tables. In particular, DEP-001 is resolved for source identity/authority; DEP-002 is OPEN; DEP-003 is OPEN; DEP-004 is IN_PROGRESS; DEP-005 is PARTIALLY_VERIFIED; DEP-006 is OWNER_VERIFICATION_REQUIRED; DEP-007 is BLOCKED; DEP-008 is OPEN; DEP-009 is owner-approved only for original owner-authored software contributions; DEP-010 is OPEN; DEP-011 is PARTIALLY_VERIFIED; DEP-012 is OPEN; DEP-013 is owner-approved for the administrative crosswalk; and DEP-014 is OPEN. This backlog closes or waives none of them.

## 3. Backlog model

### 3.1 Item types

Use EPIC/WORK PACKAGE for outcome groups; TASK for actionable engineering work; SPIKE for bounded investigation; TEST for validation; DOC for documentation; SECURITY for protective controls; EVIDENCE for actual records; RELEASE for packaging; and GOVERNANCE for approvals and phase controls. A backlog item may satisfy multiple requirements or stories; do not create one implementation task per requirement by default.

### 3.2 Product priority and execution urgency

| Field | Values | Meaning |
|---|---|---|
| Product priority | P0 / P1 / P2 | Candidate MVP-mandatory / optional / future product scope. Subject to approved scope baseline; this backlog does not freeze it. |
| Execution urgency | U0 / U1 / U2 / U3 | Immediate blocker / current-phase required / later-phase required / optional execution order. A governance or environment task can be U0 without being a product feature. |

### 3.3 Status and identifier rules

Use Backlog, Ready, In Progress, In Review, Testing, Blocked, and Done. Backlog is the default for proposed future work. Ready requires confirmed scope, available inputs/environment, satisfied predecessors, defined acceptance, safety review, required approvals, estimate or bounded investigation, and evidence expectations. Done requires the applicable deliverable, validation, approval, limitations, evidence, and handover—not merely a document or command.

Preserve SET-001–SET-015 and MNR-001–MNR-030. `WP-003-01` through `WP-009-07` below are provisional work-package labels for decomposition only; they do not replace source identifiers or establish GitHub issues. Actual Git references remain blank until authorized work creates a genuine commit.

### 3.4 Backlog item record

Each item, when adopted into an execution tracker, should record: ID/title, lifecycle phase and parent, type, description, product priority (when applicable), urgency, related requirements/stories, predecessors, effort and confidence, deliverables, validation, definition of done, Codex capability/effort recommendation, evidence, risk, actual status, and genuine Git reference. Recommendations about Codex/model usage are not execution evidence.

## 4. Work breakdown and candidate task inventory

The inventory below is a planning decomposition. Proposed effort values and day assignments originate in the supplied planning proposal and are not measured MANORAX work. Tasks in Phases 000–002 retain their existing source IDs and actual register states; summaries below are not reassigned statuses or completion claims.

### 4.1 Phase 000 — Setup

Preserve SET-001–SET-015 and their current recorded dispositions. For planning only, group remaining work as:

| Provisional work package | Consolidated focus | Proposed output | Estimate/status |
|---|---|---|---|
| WP-000-01 | Identity and project governance | Verified identity/instructions and decisions | Remaining effort unestimated; source tasks retain actual states |
| WP-000-02 | Handbook/source reconciliation | Source-grounded, conflict-aware project records | Remaining effort unestimated |
| WP-000-03 | Development environment | Supported persistent environment with evidence | SET-006 IN_PROGRESS; effort unestimated |
| WP-000-04 | Repository/GitHub governance | Verified repository and contribution state | Several blockers remain; effort unestimated |
| WP-000-05 | Documentation/evidence setup | Maintainable records and indexes | Preserve actual SET records; effort unestimated |
| WP-000-06 | Brand/licensing review | Scoped decisions and rights/clearance records | Brand matters remain open; scoped MIT intent is not publication approval |
| WP-000-07 | Setup audit/handover | Evidence-based acceptance review and owner decision | SET-015 pending; Phase 000 acceptance absent |

The historical one-day/five-hour allocation is not a remaining-work estimate and is not asserted to cover open blockers.

### 4.2 Phase 001 — Understand

Preserve the MNR source register and actual phase evidence. For planning only:

| Provisional work package | Consolidated focus | Proposed output | Estimate/status |
|---|---|---|---|
| WP-001-01 | Problem definition | Evidence-aware problem statement | Founder input absent; unestimated |
| WP-001-02 | Founder workflow | Genuine task and workflow evidence | Not established; blocked on owner input/authorization |
| WP-001-03 | Manual baseline | Observed task effort/outcome baseline | Not measured; unestimated |
| WP-001-04 | User/competitor research | Properly sourced research and limitations | No validated findings sufficient for closure; unestimated |
| WP-001-05 | Controlled local fixture | Reproducible test fixture | Specification only; experiments not run |
| WP-001-06 | Recording/workflow feasibility | Actual experiment results | P-EXP items not run |
| WP-001-07 | Runtime feasibility | Actual deterministic execution evidence | Experiments not run |
| WP-001-08 | Repair/verification feasibility | Controlled recovery and oracle evidence | Experiments not run |
| WP-001-09 | Safety/negative validation | Actual safety findings | 0/70 executed |
| WP-001-10 | Feasibility evaluation/handover | Evidence-based recommendation and owner review | Conditional/inconclusive; phase NO-GO |

These packages do not close MNR tasks or authorize experiments. The actual remaining effort cannot be estimated until prerequisites, exact scope, and owner availability are established.

### 4.3 Phase 002 — Plan

Preserve the current conditional planning sequence. Product requirements, scope, and backlog remain proposals pending owner review. The current next planning sequence includes MNR-004.06 through MNR-005.06; MNR-005.02 covers future GitHub milestones/issues, MNR-005.03 risk, MNR-005.04 traceability, MNR-005.05 acceptance criteria, and MNR-005.06 evidence strategy. These are planned deliverables, not live GitHub changes or completed tasks. Phase closure also requires the applicable report and handover. No phase-level hour estimate or completion state is established by this document.

### 4.4 Phase 003 — Design (10 proposed work packages; 15 h proposal)

| ID | Work | Estimate | Candidate predecessor(s) |
|---|---|---:|---|
| WP-003-01 | System context and architecture | 2 h | Approved applicable requirements and phase authorization |
| WP-003-02 | Structured workflow contract | 2 h | WP-003-01 |
| WP-003-03 | Logical/physical persistence design | 1.5 h | WP-003-02 |
| WP-003-04 | Backend API and extension interface design | 1.5 h | WP-003-01, WP-003-02 |
| WP-003-05 | Deterministic runtime and lifecycle design | 1.5 h | WP-003-02 |
| WP-003-06 | Failure detection and repair design | 2 h | WP-003-05 |
| WP-003-07 | Permission, approval, and privacy design | 1.5 h | WP-003-01, WP-003-05 |
| WP-003-08 | Outcome verification and versioning design | 1 h | WP-003-03, WP-003-05 |
| WP-003-09 | UI/UX and interaction design | 1.5 h | Approved interaction contracts |
| WP-003-10 | Architecture review and design handover | 0.5 h | WP-003-01–09 |

Deliverables proposed for the authorized design phase include architecture/decision records, workflow schema, persistence and interface contracts, runtime states, bounded failure/repair behavior, permission/approval model, verification specification, and UI/UX design. These are not approved architecture decisions.

### 4.5 Phase 004 — Build (28 proposed work packages; 60 h proposal)

| ID | Work | Estimate | Candidate predecessor(s) |
|---|---|---:|---|
| WP-004-01 | Initialize approved frontend/backend foundation | 2 h | MS-003; verified environment |
| WP-004-02 | Structured workflow models and validation | 2 h | WP-004-01 |
| WP-004-03 | Local persistence foundation | 2.5 h | WP-004-02 |
| WP-004-04 | Permission and safe-action foundation | 2.5 h | WP-004-02 |
| WP-004-05 | Browser recorder foundation | 2.5 h | WP-004-01, WP-004-04 |
| WP-004-06 | Supported action capture | 3 h | WP-004-05 |
| WP-004-07 | Recording ordering and sensitive-data protection | 2.5 h | WP-004-06 |
| WP-004-08 | Convert recorded actions into validated workflows | 2 h | WP-004-02, WP-004-07 |
| WP-004-09 | Local workflow management operations | 2 h | WP-004-03, WP-004-08 |
| WP-004-10 | Workflow inspection/editing interface | 3 h | WP-004-09 |
| WP-004-11 | Controlled Playwright runtime | 3 h | WP-004-02, WP-004-04 |
| WP-004-12 | Supported action handlers | 3 h | WP-004-11 |
| WP-004-13 | Execution lifecycle and step results | 2 h | WP-004-12 |
| WP-004-14 | Minimum execution monitoring interface | 2 h | WP-004-13 |
| WP-004-15 | Controlled output collection and run provenance | 2 h | WP-004-12, WP-004-13 |
| WP-004-16 | Actual CSV outcome verification | 2 h | WP-004-15 |
| WP-004-17 | Integrate verification with final run disposition | 1 h | WP-004-16 |
| WP-004-18 | Supported failure classification | 2 h | WP-004-13 |
| WP-004-19 | Bounded alternative discovery | 3 h | WP-004-18, WP-004-04 |
| WP-004-20 | Explained, bounded repair proposals | 2 h | WP-004-19 |
| WP-004-21 | Human approval/rejection enforcement | 3 h | WP-004-20, WP-004-04 |
| WP-004-22 | Controlled approved repair execution | 2 h | WP-004-21, WP-004-17 |
| WP-004-23 | Integrate repair review into execution UI | 2 h | WP-004-14, WP-004-21 |
| WP-004-24 | Immutable workflow version history | 2 h | WP-004-03, WP-004-09 |
| WP-004-25 | Authorized repair persistence | 1 h | WP-004-22, WP-004-24 |
| WP-004-26 | Workflow restoration/history interface | 2 h | WP-004-24 |
| WP-004-27 | Integrate minimum application navigation/readiness | 1 h | Applicable UI work packages |
| WP-004-28 | Integrated vertical-slice smoke validation | 1 h | Mandatory build work packages |

Workstream subtotals in the supplied planning proposal: foundation 9 h; recorder 8 h; generation/management 7 h; runtime/monitoring 10 h; verification 5 h; failure/repair 14 h; history/rollback 5 h; integration 2 h. These estimates are aggressive, unmeasured, and low confidence where feasibility/integration is unknown. Documentation, test, and evidence work cannot be treated as free. A proposed Playwright/extension direction remains subject to approved requirements, compatibility evidence, and design review.

### 4.6 Phase 005 — Test (9 proposed work packages; 20 h proposal)

| ID | Work | Estimate | Candidate predecessor(s) |
|---|---|---:|---|
| WP-005-01 | Verify test environment and fixture contracts | 1 h | Implemented candidate and test specifications |
| WP-005-02 | Critical unit and contract tests | 3 h | Applicable implemented components |
| WP-005-03 | Component integration tests | 3 h | Implemented component interfaces |
| WP-005-04 | Normal and repaired workflow E2E tests | 3 h | Integrated MVP candidate |
| WP-005-05 | Permission and approval negative tests | 3 h | Security/repair implementation |
| WP-005-06 | Outcome verification and history integrity tests | 2 h | Verification/versioning implementation |
| WP-005-07 | Bounded performance/reliability benchmarks | 2 h | Stable baseline and approved targets |
| WP-005-08 | Correct priority defects and rerun affected tests | 2 h | Actual defect findings |
| WP-005-09 | Test report and phase handover | 1 h | Actual executed test evidence |

Validation starts during authorized design/build activity; Phase 005 consolidates testing and does not imply tests were run earlier. A release cannot be deemed ready with unresolved mandatory permission, safety, outcome-correctness, or history-integrity failures.

### 4.7 Phase 006 — Review (5 proposed work packages; 5 h proposal)

| ID | Work | Estimate | Candidate predecessor(s) |
|---|---|---:|---|
| WP-006-01 | Architecture/code consistency review | 1 h | Integrated candidate |
| WP-006-02 | Security/privacy/permission review | 1 h | Actual implementation and validation evidence |
| WP-006-03 | Requirements/acceptance coverage audit | 1 h | Approved baseline and traceability evidence |
| WP-006-04 | Priority corrective work | 1.5 h | Review findings; estimate to be reforecast |
| WP-006-05 | Review report and release recommendation | 0.5 h | Findings disposition |

The five-hour allocation is conditional on defect severity and does not bound corrective work.

### 4.8 Phase 007 — Deploy (6 proposed work packages; 10 h proposal)

| ID | Work | Estimate | Candidate predecessor(s) |
|---|---|---:|---|
| WP-007-01 | Select approved local release packaging | 1 h | Approved design/release constraints |
| WP-007-02 | Prepare reproducible frontend/backend/extension artifacts | 3 h | Release candidate |
| WP-007-03 | Installation and startup documentation | 2 h | Packaging choice |
| WP-007-04 | Validate install in supported clean environment | 2 h | Reproducible artifacts and verified host |
| WP-007-05 | Prepare runnable release and smoke verification | 1.5 h | Clean install result |
| WP-007-06 | Deployment report and handover | 0.5 h | Actual deployment verification |

Prefer the simplest verified runnable release. Docker is conditional on verified environment readiness and demonstrated packaging value.

### 4.9 Phase 008 — Automate (5 proposed work packages; 5 h proposal)

| ID | Work | Estimate | Candidate predecessor(s) |
|---|---|---:|---|
| WP-008-01 | Finalize continuous integration checks | 2 h | Repository/build readiness |
| WP-008-02 | Finalize automated regression validation | 1 h | Stable validation suite |
| WP-008-03 | Finalize approved build/release automation | 1 h | Release process approval |
| WP-008-04 | Evidence/documentation consistency automation | 0.5 h | Stable record formats |
| WP-008-05 | Automation report and handover | 0.5 h | Actual automation run evidence |

Useful CI and tests may begin earlier if separately authorized; Phase 008 consolidates lifecycle automation rather than requiring all automation to wait.

### 4.10 Phase 009 — Final Submission (7 proposed work packages; 10 h proposal)

| ID | Work | Estimate | Candidate predecessor(s) |
|---|---|---:|---|
| WP-009-01 | Final repository/README audit | 1 h | Release candidate and phase records |
| WP-009-02 | Consolidate Codex evidence pack | 2 h | Contemporaneous evidence records |
| WP-009-03 | Prepare actual working demonstration | 2 h | Runnable validated product |
| WP-009-04 | Check deliverables against verified competition rules | 1 h | DEP-003 verified rules |
| WP-009-05 | Correct final documentation/release issues | 1 h | Audit findings |
| WP-009-06 | Prepare submission materials and owner review | 2 h | Verified deliverables and approval |
| WP-009-07 | Final authorized submission verification | 1 h | Explicit submission authorization |

No competition submission, deadline, eligibility, or scoring result is claimed.

## 5. Effort and capacity model

The supplied scenario assumes one human developer and six focused hours per project day. It gives 180 gross hours over 30 days and reserves 30 hours, leaving 150 planned hours. Alternative capacity scenarios in that proposal are 3 h/day = 72 h after a 20% reserve, 4 h/day = 96 h, 5 h/day = 120 h, 6 h/day = 144 h by the 20% method, and 8 h/day = 192 h. The main schedule uses a different fixed 30-hour reserve, yielding 150 h. This inconsistency must be resolved before treating a capacity figure as a baseline.

The phase allocation table in the supplied plan totals 150 h: Phases 000–002 receive a combined 25 h and Phases 003–009 receive 125 h. The detailed 70 proposed WPs in Phases 003–009 total 125 h. This arithmetic does **not** establish that unresolved prior-phase work fits in 25 h. Actual available owner hours, interruption/context-switching overhead, remaining corrective work, and external deadline are unknown. Therefore:

- 150 h is a hypothetical planning scenario, not confirmed capacity.
- Phase 000/001 remaining effort is **not estimated**.
- Total remaining work and capacity shortfall are **unknown**; no claim that 30 days is achievable is supported.
- Future engineering estimates are low confidence or blocked pending scope, feasibility, and approved design.
- Codex is an assistant to one developer, not additional independent human capacity or review capacity.

Use three-point estimates O/M/P and PERT `E=(O+4M+P)/6` when evidence permits. The supplied recorder/runtime/repair/test examples are illustrative, not observed project estimates; they are not reused as commitments. Re-estimate when actual investigation or implementation evidence becomes available.

## 6. Dependencies and critical path

### 6.1 Major dependency sequence

Previous-phase readiness and required approvals → reconciled/approved requirements and scope → architecture and workflow contract → permission and persistence foundations → recorder, workflow management, and deterministic runtime → baseline execution → actual outcome verification → supported failure classification → bounded alternative discovery → repair proposal → proposal-specific human approval → controlled repair execution → verified repaired outcome → immutable version history/restoration → mandatory acceptance and negative tests → release review → reproducible packaging → final submission.

This is a candidate dependency structure. It includes finish-to-start, data, environment, verification, and owner-approval dependencies. It does not specify technical architecture. Independent documentation and planning work may proceed only within its authorized scope; blocked execution tasks remain blocked.

### 6.2 Critical-path status

Candidate delivery-critical chain: prior-phase blocker resolution → scope/requirements approval → design contracts → permission foundation → recorder/structured workflow → deterministic execution → outcome verification → controlled repair and approval → history/restoration → mandatory acceptance → review → runnable package → verified submission.

This is **not a computed critical path**. Actual CPM durations/float cannot be calculated confidently because the complete canonical backlog, remaining work, all dependencies, actual estimates, owner availability, approval dates, feasibility tasks, and verified competition deadline are unavailable. The single-developer resource constraint can also make non-dependent tasks sequential. Do not use the illustrative six-task CPM example in the source prompt as MANORAX schedule evidence.

## 7. Proposed sprint and original project-day allocation

The following are the supplied original project-day allocations. They do not establish actual elapsed days or a current forecast.

| Sprint | Proposed days | Proposed goal | Proposal effort |
|---|---|---|---:|
| Sprint 0 | 1–5 | Setup, understanding, conditional planning | 25 h |
| Sprint 1 | 6–10 | Design and engineering foundation | 25 h |
| Sprint 2 | 11–15 | Recording, workflows, normal execution | 25 h |
| Sprint 3 | 16–20 | Verification, controlled repair, history | 25 h |
| Sprint 4 | 21–25 | Testing, defect correction, review | 25 h |
| Sprint 5 | 26–30 | Delivery, automation, submission | 25 h |

| Project day | Phase | Proposed primary focus | Candidate checkpoint |
|---:|---|---|---|
| 1 | 000 | Setup/governance | Foundation assessment |
| 2 | 001 | Problem, founder workflow, research | Evidence review (not a claim of findings) |
| 3 | 001 | Feasibility and safety | Experiment-based assessment (not run) |
| 4 | 002 | PRD/SRS/FR/NFR/stories/scope | Reviewed planning candidate |
| 5 | 002 | Backlog/GitHub/risk/traceability/evidence | Planning candidate |
| 6 | 003 | Architecture and workflow contract | Contract review |
| 7 | 003 | Persistence, API, runtime design | Design review |
| 8 | 003 | Repair, security, verification, UI review | Design handover candidate |
| 9 | 004 | Application foundation/workflow validation | Runnable foundation candidate |
| 10 | 004 | Persistence and permissions | Protected foundation candidate |
| 11 | 004 | Recorder foundation/capture | Recording candidate |
| 12 | 004 | Recording privacy and workflow generation | Structured workflow candidate |
| 13 | 004 | Workflow management/editor | Managed workflow candidate |
| 14 | 004 | Runtime/actions | Execution candidate |
| 15 | 004 | Lifecycle/monitoring/integration | Observable execution candidate |
| 16 | 004 | Outcome verification/failure handling | Verified baseline candidate |
| 17 | 004 | Failure detection/alternative discovery | Recovery foundation candidate |
| 18 | 004 | Repair proposals/approval | Reviewable repair candidate |
| 19 | 004 | Approved repair execution/interface | Controlled repair candidate |
| 20 | 004 | History/rollback/integration | Integrated MVP candidate |
| 21 | 005 | Unit/contract validation | Findings only after actual runs |
| 22 | 005 | Integration/E2E validation | Findings only after actual runs |
| 23 | 005 | Security/approval negative validation | Safety findings only after actual runs |
| 24 | 005 | Reliability/integrity/regression | Acceptance assessment |
| 25 | 006 | Architecture/security/release review | Review candidate |
| 26 | 007 | Packaging/build artifacts | Release package candidate |
| 27 | 007 | Clean installation/runnable verification | Verified delivery only if performed |
| 28 | 008 | CI/regression/release automation | Automation evidence only if performed |
| 29 | 009 | Evidence pack/README/demo | Submission materials candidate |
| 30 | 009 | Final audit/owner approval/submission | Final decision; not pre-authorized |

Resource-level the actual schedule only after remaining work and availability are established. Shift dependent work when prerequisites are blocked; do not mark protected tasks Ready before the required approval/evidence exists.

## 8. Milestone proposals

| Milestone | Candidate outcome | Gate / evidence boundary |
|---|---|---|
| MS-000 | Project foundation assessed | Mandatory prerequisites and open blockers documented; owner acceptance remains separate |
| MS-001 | Product concept understood | Genuine problem evidence, feasibility, safety, and handover conditions actually satisfied |
| MS-002 | Product requirements and development plan ready | Required artifacts reviewed; Phase 002 completion/approval separately decided |
| MS-003 | Architecture and engineering contracts ready | Authorized design reviewed; no inferred architecture approval |
| MS-004 | Integrated mandatory MVP implementation candidate | Actual integrated implementation and smoke evidence |
| MS-005 | Mandatory acceptance/safety assessed | Actual validation executed; critical failures resolved or explicitly block release |
| MS-006 | Release candidate reviewed | Review findings and disposition recorded |
| MS-007 | Reproducibly runnable release | Clean supported environment verified |
| MS-008 | Engineering automation verified | Actual CI/automation result recorded |
| MS-009 | Competition submission package ready | Applicable rules verified and owner approval obtained |

Milestones are proposals and are not live GitHub milestones.

## 9. Safety, quality, documentation, and evidence work

Security, privacy, permissions, genuine human approval, and actual outcome verification are cross-cutting mandatory planning concerns. Never execute unrestricted generated browser code. Do not let approval bypass permissions. Do not record credentials/session data or put personal/sensitive values in workflows, logs, screenshots, or evidence. Keep changed-locator repair gated until applicable approval enforcement and negative validation exist. Preserve truthful run states, provenance, immutable history, bounded cancellation/retry behavior, and abstention on unsupported/ambiguous conditions as requirements to reconcile and validate.

Testing begins during authorized implementation and should cover applicable unit/contracts, component integration, normal and repaired workflows, negative permission/approval paths, wrong/missing/stale outputs, history integrity, bounded performance/reliability, regression, and actual release installation. No test status is inferred from this plan. Performance thresholds remain subject to approved quality requirements.

For every adopted item, retain contemporaneous source/prompt reference, actual activity/tool/model/effort where exposed, changed artifacts, command and result, failures/skips, limitations, sanitized evidence paths, approval, handover, and genuine commit SHA only if one exists. Follow [CODEX_EVIDENCE_POLICY.md](../master/CODEX_EVIDENCE_POLICY.md). Do not retrospectively invent elapsed work, screenshots, model settings, tests, evidence, or commits.

## 10. Contingency and schedule recovery

The supplied main scenario reserves 30 hours: 8 for previous-phase corrective work, 5 environment/integration, 5 recording/runtime, 4 repair/verification, 5 critical defects, and 3 packaging/submission. This allocation is illustrative and does not cap actual corrective effort or establish that 30 hours is sufficient.

If delivery is threatened: defer optional P1; remove unapproved convenience scope; simplify interface breadth; narrow supported interactions only through approved scope decisions; constrain repair to a valid controlled case; prioritize critical integration and validation; and reforecast with the owner. If mandatory work exceeds confirmed capacity, stop and request an explicit owner schedule or scope decision. Do not weaken permissions, approval, privacy, or outcome verification to recover time.

| Scenario | Condition | Response |
|---|---|---|
| Optimistic | Blockers resolved; feasibility demonstrated; capacity confirmed | Reassess whether the proposed allocation is achievable |
| Constrained | Corrective work remains | Re-estimate and use reserve only with visibility |
| Delayed | Significant feasibility/integration issues | Reforecast; preserve safety and phase gates |
| Blocked | Mandatory source, safety, environment, or approval dependency unavailable | Keep dependent work Blocked; perform only independently authorized work |

## 11. Backlog governance

### Definition of Ready

An item may move to Ready only when its objective, scope, priority/urgency, requirement links, predecessors, inputs, environment, acceptance, safety impact, required approvals, effort or bounded investigation, and evidence needs are sufficiently clear. A missing prerequisite or unresolved mandatory authority keeps the item Backlog/Blocked.

### Definition of Done

Applicable authorized scope is delivered; required artifacts exist; validation was actually executed; acceptance conditions are satisfied; security/privacy constraints are preserved; documentation/evidence are current; actual Codex metadata is recorded where exposed; limitations are explicit; required human review is complete; genuine Git references are recorded when applicable; and dependent-task handover is prepared. Criteria vary by task type.

Refine the backlog at phase entry, daily execution review, sprint checkpoints, critical defect discovery, scope/feasibility change, release review, and final audit. Report task completion, effort, requirement coverage, executed validation, validation success, verified P0 readiness, evidence coverage, and milestone readiness separately; no single percentage represents product readiness.

## 12. Open owner decisions and dependencies

Before converting this proposal into an approved schedule or executable tracker, obtain or resolve as applicable:

1. Actual focused hours, availability pattern, and realistic start/remaining schedule.
2. Verified competition edition, deadline, eligibility, rules, rubric, and deliverables (DEP-003).
3. Formal Phase 000 acceptance and required phase handover (DEP-002 and blocker register).
4. Phase 001 evidence and safety/feasibility disposition, including founder workflow/baseline evidence (DEP-014 and experiment register).
5. Approved and reconciled requirements/MVP boundaries, including the pending MNR-004.06 Gate B and formal baseline decision.
6. Environment readiness and compatibility evidence (DEP-004).
7. GitHub identity/settings and project access; live issue/milestone state must be refreshed before separately authorized writes (DEP-005/007).
8. Source/task conflict dispositions and historical provenance (DEP-011/012), with no retrospective reconstruction.
9. Dependencies, estimates, approval timing, and actual capacity sufficient to compute a forecast and critical path.

All current DEP-001–DEP-014 statuses remain governed by the dependency register. This backlog does not close, defer, or waive any dependency.

## 13. Change control

For any proposed change to an approved future backlog/schedule baseline, record the request and source; affected task/requirement/story IDs; user, safety, privacy, acceptance, feasibility, dependency, capacity, effort, deadline, and evidence impacts; alternatives; owner decision; and version reference. Changes to mandatory product intent, quality requirements, or scope require the applicable separate approval. A schedule change does not silently change product scope, and documentation approval does not authorize implementation or publication.

## 14. Validation and acceptance of this planning artifact

For this document task, review that source identifiers and actual statuses are preserved; estimates are labeled as proposals; planned work is not presented as complete; dependency and scope uncertainty is explicit; the critical path is correctly labeled uncomputed; safety and evidence work are included; and all relative links resolve. No application test, feasibility experiment, GitHub write, installation, external research, production change, staging, commit, push, or phase progression is part of this artifact.

## 15. Task disposition and handover

**MNR-005.01 status:** conditional backlog draft prepared; owner review pending.
**Schedule baseline:** not approved.
**MVP baseline:** approval pending; scope not frozen.
**Remaining work forecast / capacity shortfall:** unknown; Phase 000/001 effort and owner availability are not established.
**Critical path:** candidate sequence identified; CPM not computed.
**GitHub milestones/issues:** not created; MNR-005.02 remains separate.
**Formal Phase 002 entry:** NOT MET / NO-GO.
**Implementation authorization:** not granted by this document.
**Commit/publication:** none; separate gates required.

The next proposed task is MNR-005.02 — GitHub Milestones and Issues, subject to its task scope, current remote-state verification, explicit authorization for external changes, and applicable phase gates.
