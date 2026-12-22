# Phase 003 — Plan — Part A, Section 2

## Complete Phase 003 Description

**Status:** DRAFT — conditional planning; owner review pending
**Prepared:** 2026-12-16 (Asia/Calcutta)
**Source:** Owner-supplied Phase 003 Section 2 planning material and repository records
**Formal Phase 003 entry:** NOT MET / NO-GO
**Planning scope:** Description and readiness planning only

> This draft reconciles the supplied description against current repository evidence. It does not establish a formal phase start, approve architecture or requirements, authorize implementation/scaffolding, or claim design validation.

## 2.1 Phase introduction

Phase 003 is intended to translate approved product and software requirements, feasibility findings, acceptance criteria, risks and constraints into technical designs that can guide later implementation. Its purpose is to make design decisions explicit and traceable, not to convert proposals or assumptions into approved facts.

The planned product direction is local-first browser automation with reusable structured workflows, deterministic supported execution, controlled repair proposals and verification of actual outcomes. These remain planned capabilities. Phase 001 evidence has not established a working MANORAX product or complete technical feasibility.

## 2.2 Formal phase definition — proposed

| Attribute | Current planning description | Authority/status |
|---|---|---|
| Phase | 003 | Owner-specified lifecycle label. |
| Name | Design | Owner-specified lifecycle name. |
| Previous phase | 002 — Plan | Formal exit/handover not approved; entry is NO-GO. |
| Next phase | 004 — Build | Requires Phase 003 exit and separate authorization. |
| Main objective | Prepare traceable technical designs and contracts for an approved product baseline | Proposed objective, subject to approved inputs. |
| Task groups | MNR-006, MNR-007, MNR-008 | Supplied planning labels; detailed mappings require source reconciliation. |
| Design activities | Fourteen activities in the supplied outline | Proposed inventory, not verified as the authoritative task list. |
| Planned duration | Days 6–8 | Owner-supplied estimate; not verified or approved as a schedule. |
| Environment | Windows, Antigravity, OpenAI Codex Plugin, PowerShell, Git and GitHub | Intended environment; actual configuration and access remain subject to repository evidence. |
| Recommended reasoning effort | High for consequential design, Medium for routine tasks | Recommendation only; actual settings must be recorded when exposed. |
| Production implementation | Deferred to Phase 004 | No Phase 004 or scaffolding authorization follows from this draft. |
| Formal entry/completion | Not established | Current formal entry disposition remains NO-GO. |

## 2.3 Purpose: reduce design ambiguity

Requirements describe outcomes; a design may propose how to realize them only after the requirement is approved and feasibility limits are understood. Questions such as failure classification, repair eligibility, candidate comparison, authorization, retries, safe termination, outcome verification, versioning and rollback remain open. This section records these as future design questions and selects no algorithms, thresholds, interfaces or policies.

## 2.4 Proposed design principles

Use the following as planning considerations, subject to source and requirements reconciliation:

- Prefer local processing and storage where approved requirements support it.
- Restrict execution to deterministic, validated, supported operations.
- Design security, privacy, permissions and human approval into any future contracts.
- Fail safely when state, target identity or authorization is ambiguous.
- Verify user-visible outcomes instead of assuming that an issued action succeeded.
- Keep optional intelligence bounded and subordinate to a deterministic core.
- Prefer maintainable interfaces and the least complex design that meets approved requirements.
- Trace designs, decisions, validation and evidence to their source requirements.
- Distinguish measured or demonstrated capability from hypothesis and proposed behavior.

These are design principles for review, not architecture decisions.

## 2.5 Inputs and outputs

### Intended inputs and actual state

| Input | Repository state |
|---|---|
| Handbook V3.0 | Owner-confirmed complete and authoritative on 2026-12-14; verification, SHA-256 and limitations recorded in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md`; PDF remains external. |
| Approved PRD | PRD exists as conditional draft; approval not established. |
| Approved SRS | Required `SRS.md` not located. |
| Requirements traceability | Draft exists; MNR-005.04 Gate B review pending. |
| Product backlog | Conditional draft; schedule/effort not approved. |
| Phase 002 risk register | Required named artifact not located; master carry-forward risk register is not a substitute. |
| Acceptance criteria | MNR-005.05 draft received Gate B acceptance within stated document scope; criteria/thresholds remain proposals and product tests are NOT RUN. |
| Phase 001 feasibility evidence | Inconclusive; no completed evidence establishes a production-ready capability. |
| Phase 002 report and handover | Present as conditional drafts; Phase 002 completion is NO-GO and Phase 003 progression is not authorized. |
| Repository instructions and security policy | Available in repository; follow their current versions. |
| Dependencies and restrictions | Current status is in `docs/phase-001-understand/DEPENDENCY_REGISTER.md`; preserve each individual status. |

### Candidate outputs, only if later authorized

Possible design outputs include architecture and component descriptions, structured workflow/event contracts, API/database specifications, recorder/execution/repair/verification designs, threat and permission analysis, UI/UX specifications, design decisions, validation records, and a phase report/handover. The supplied filenames and deliverable count are proposed pending task/source verification. None is approved or completed by this description.

## 2.6 Major design domains — proposed inventory

Potential areas for later requirements-led analysis include system/component boundaries; browser recording; workflow representation and persistence; deterministic execution; supported failure detection; controlled repair; outcome validation; authorization; API/data contracts; security/privacy; state management; UI/UX; and conditional technical scaffolding. Proposed priority labels in the supplied outline are not adopted as an approved priority baseline.

## 2.7 High-level architecture context

The supplied logical architecture may be used as a question map for identifying responsibilities and interfaces. It is **not** an HLD, approved architecture, selected topology, or decision record. Any future architecture proposal must compare appropriate alternatives against approved requirements, feasibility, security, environment, capacity and MVP constraints; document assumptions and owner decisions.

## 2.8 Local-first context

Local-first behavior is a project direction, not a finalized topology. Future analysis should identify which data and processing can remain local, whether a local service is needed, what browser-extension boundaries exist, and how authentication, origin checks and data retention work. No backend, worker, extension messaging protocol, database or network boundary is selected here.

## 2.9 Browser recorder context

Future recorder design may need to specify consent, supported event types, capture boundaries, sensitive-field filtering, origin restrictions, event normalization and provenance. Browser/version support and actual recorder feasibility remain unverified. This section does not authorize browser access, collection, extension code or a recorder implementation.

## 2.10 Structured workflow context

Future workflow contracts should be derived from approved functional and safety requirements and validated against supported operation allowlists. Schema versions, selectors, data handling, imports, validation and migration are open design topics. No JSON schema or executable workflow contract is approved by this draft.

## 2.11 Deterministic execution context

Future execution design may define action preconditions, deterministic operation semantics, timeouts, retry limits, cancellation, state reporting, permission enforcement and failure handling. Each remains a design question until source requirements and feasibility are reconciled. No execution engine or state transition is approved here.

## 2.12 Controlled repair context

Future repair analysis may cover supported failure categories, eligibility, candidate discovery, ranking, rejection/abstention, exact approval binding, persistence, retry limits and safe termination. No repair algorithm, score, confidence threshold or automatic repair permission is selected. Any repair that can cause sensitive side effects must be bounded by suitable human approval and permission checks.

## 2.13 Outcome validation context

Future validation design should distinguish action completion from user-goal completion and define observable, independent success/failure oracles. It must specify evidence provenance, stale/ambiguous results and safe failure behavior. No success guarantee or verification mechanism is approved or demonstrated here.

## 2.14 Workflow versioning and rollback context

Version history, repair provenance, approval records, restoration and rollback are candidate design topics. Retention, immutability, storage and recovery policies require approved requirements and privacy/security analysis. No persistence or rollback design is chosen.

## 2.15 Database and persistence context

Potential information categories include workflow definitions/versions, runs/steps, approvals, repair proposals, validation results and audit metadata. These are prompts for later data-needs analysis, not approved entities. No database engine, schema, retention period or entity relationship is approved.

## 2.16 API context

If an API is required by verified architecture and environment evidence, its contracts should define authentication, authorization, validation, errors, idempotency, versioning and data minimization. Whether an API or local service is needed remains open. No REST/OpenAPI contract or endpoint is approved.

## 2.17 Security, authorization and privacy context

Future design work must identify assets, trust boundaries, threats, least privilege, authentication, origin restrictions, secret/session handling, prompt-injection exposure, import validation, local-service exposure, resource limits, audit records and privacy minimization. These are requirements-analysis topics, not controls verified as implemented. Follow `SECURITY.md` and the repository contract. Never execute unrestricted AI-generated browser code; use validated structured operations and verify actual outcomes.

## 2.18 Optional AI context

Optional AI use, if approved, must not bypass deterministic controls or permissions. Future analysis should specify permitted inputs/outputs, data exposure, privacy, failure/abstention behavior and validation. No model, provider, API call, external dependency or AI-generated action execution is selected or authorized here.

## 2.19 Execution and repair state-machine context

State machines may later clarify legal transitions, cancellation, retry, approval waiting, repair proposal, outcome verification and terminal failure. Transitions must be traceable to approved requirements and safety controls. No state names, transition graph or implementation contract is baselined here.

## 2.20 UI/UX context

Future interaction design may need to cover workflow management, recording consent, execution status, failures, repair explanations, approval/rejection, verification results and recovery. User journeys/personas remain unvalidated research inputs. No screen flow, visual layout or usability result is approved by this description.

## 2.21 Design system context

Typography, color, components, status semantics and accessibility may be considered only after applicable brand, rights, contrast and usability constraints are reconciled. The provisional project name and assets do not have final commercial clearance or universal accessibility validation. No design system is approved.

## 2.22 Technical scaffolding boundary

The supplied outline calls scaffolding conditional. It is not authorized by this phase description. Repository/module structure may be documented as a proposal; creating application packages, frontend/backend/extension skeletons, configuration for production, installs or runnable code requires the applicable phase gate, exact task scope and separate authorization. Full feature implementation belongs to later authorized build work.

## 2.23 Candidate task inventory

The supplied inventory groups activities under MNR-006, MNR-007 and MNR-008 and names candidate outputs such as HLD/LLD, workflow schema, recorder/execution/repair designs, database/API contracts, threat model, state machines and UI specifications. Preserve these as proposed inventory entries. Verify the original MNR task mapping and the claimed activity count against the authoritative sources before assigning final identifiers, splitting tasks or declaring completeness.

## 2.24 Candidate deliverables

The supplied list includes architecture/design documents, database and API specifications, machine-readable contracts, workflow/recorder/execution/repair/validation specifications, threat model, UI/UX/design system, ADRs, phase report and handover. This is a candidate list only. File paths, whether a deliverable is mandatory, ownership, approval state and acceptance criteria must be verified before execution.

## 2.25 Candidate dependency sequence

The supplied dependency sequence—previous-phase verification, approved requirements/MVP, architecture alternatives, security/trust-boundary analysis, component contracts, workflow and recorder contracts, state/persistence/API design, UI/UX, integrated validation and review—is a planning proposal. It cannot be treated as an active schedule while Phase 002 is NO-GO. Re-sequence only after entry criteria and approved inputs exist.

## 2.26 Codex usage

Use Codex capabilities appropriate to the authorized task and record actual model family/identifier, reasoning setting, tools, files, prompt reference, checks, limitations and Git references when exposed. The supplied High/Medium effort suggestions are recommendations, not actual-use evidence. Do not provide or execute individual design-task prompts as part of this description; the supplied brief explicitly defers them.

## 2.27 Competition relationship

The supplied judging categories and weights are not verified official criteria. DEP-003 remains OPEN; the applicable event, edition, rules, eligibility and rubric have not been established. Do not score design work or claim competition compliance from this proposed mapping.

## 2.28 Candidate design risks

The supplied risk categories include incomplete Phase 002 inputs, unresolved requirements, over-complexity, unsupported recording, ambiguous targets, unsafe repair, weak outcome verification, sensitive-data exposure, inconsistent contracts, excessive UI scope, premature scaffolding, external AI dependence, insufficient evidence and time pressure. Treat these as candidate risk topics. Add or change entries in the authoritative risk register only through its governed process; the Phase 002 task-specific risk register remains missing.

## 2.29 Candidate validation activities

Future design validation may check requirements coverage; architecture consistency; valid/invalid schema examples; recorder/action constraints; execution/error contracts; repair authorization/abstention; outcome oracles; data/API consistency; threat-to-control traceability; state-machine transitions; UI journey coverage; authorized scaffolding checks; and evidence links. Validation states must follow repository conventions and record actual scope/results. No such design validation was run for this planning task.

## 2.30 Definition of done — proposed, not adopted

The supplied criteria mention formal entry, verified prior artifacts, confirmed MVP, assessed conflicts/dependencies, approved architecture/design, validated workflow/API/database contracts, reviewed threat/permission design, completed UI/UX, traceability, genuine evidence and owner approval. This list is a proposal. It must be reconciled with the verified Handbook, approved requirements and `PHASE_HANDOVER_PROTOCOL.md` before it is used as a governing definition of done. Current status is not complete; formal entry remains NO-GO.

## 2.31 Expected outcome — conditional

If Phase 003 is later authorized and completed, its intended outcome is a coherent, approved, traceable set of technical designs sufficient to inform Phase 004. That outcome is conditional; no architecture, technical contract or implementation-readiness result exists yet.

## 2.32 Dependencies and blockers

The attachment labels all DEP-001–014 “resolution unverified.” That statement conflicts with current repository evidence. Use the authoritative [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md) and the corrected 14-item snapshot in [Part A, Section 1](PART_A_SECTION_01_LIFECYCLE_AND_POSITION.md). No dependency is closed or waived by this section. Formal Phase 002 exit remains NO-GO, so Phase 003 entry is not authorized.

## Section 2 disposition

**Draft prepared for review; section completion not formally accepted.** The supplied description provides a useful design-domain checklist, but its task inventory, schedule, priority, competition mapping, definition of done and technical proposals remain unverified or provisional. No individual design task was started, no Codex implementation prompt was produced, no architecture was approved, and no application/scaffold work was performed.

## References

- [Phase 003 planning overview](README.md)
- [Part A, Section 1 — lifecycle and position](PART_A_SECTION_01_LIFECYCLE_AND_POSITION.md)
- [Phase 002 assessment](../phase-002-plan/PHASE_002_REPORT.md)
- [Phase 002 handover draft](../phase-002-plan/HANDOVER.md)
- [Phase 002 entry criteria](../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md)
- [Dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md)
- [Handbook verification](../phase-001-understand/HANDBOOK_VERIFICATION.md)
- [Phase handover protocol](../master/PHASE_HANDOVER_PROTOCOL.md)
