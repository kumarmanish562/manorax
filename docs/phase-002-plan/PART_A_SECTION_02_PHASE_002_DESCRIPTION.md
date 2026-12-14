# MANORAX Phase 002 — Plan
## Part A — Phase Understanding and Project Context
### Section 2 — Complete Phase 002 Description

**Project:** MANORAX — Intelligent Self-Healing Automation Platform
**Tagline:** Automate once. Evolve forever.
**Development philosophy:** Record. Execute. Heal. Evolve.
**Document status:** Conditional planning draft; owner review and formal gates remain pending.
**As-of date:** 2026-12-14

> This section consolidates the owner-supplied Section 2 planning material into a repository draft and corrects stale claims against current records. It is not an approved requirements baseline, MVP freeze, or evidence of phase completion. Phase 002 planning preparation is conditionally authorized; formal Phase 002 entry remains NO-GO / NOT AUTHORIZED under [entry criteria](../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md).

## 2.1 Phase identity and current authority

| Field | Current planning record |
|---|---|
| Phase | 002 — Plan |
| Lifecycle position | Third phase when counting Phase 000 |
| Prior / next phase | 001 — Understand / 003 — Design |
| Primary source work units | MNR-004 and MNR-005 |
| Conditional planning authorization | Owner authorized planning preparation on 2026-12-14 |
| Formal Phase 002 entry | NOT MET; formal entry NO-GO / NOT AUTHORIZED |
| Phase 001 | PLANNED / NO-GO; human MNR-003.12 Gate B review pending |
| Phase 000 | Formal acceptance remains blocked/open |
| MVP freeze / requirements approval | Not authorized / pending owner review |
| Production design or implementation | Not authorized by this planning authorization |

The supplied roadmap describes a proposed two-day allocation (Days 4–5). Those are roadmap indices, not verified calendar dates, a deadline, an effort estimate, or a commitment. The owner supplied Windows, Antigravity, and the OpenAI Codex plugin as context; actual availability, configuration, compatibility, and use must be evidenced separately. Codex model and reasoning-effort recommendations below are not usage records.

## 2.2 What Phase 002 does

Phase 002 organizes the intended product, its evidence-backed requirements, candidate scope, development work, acceptance evidence, risks, and dependencies so that later authorized work can be planned coherently. It addresses:

| Planning question | Intended planning artifact or analysis |
|---|---|
| What product outcome is intended, and for whom? | PRD, problem/user evidence, use cases, user stories |
| What behavior and constraints are required? | SRS and traceable functional/nonfunctional requirements |
| What is essential, optional, or deferred? | Proposed MVP scope and unresolved-scope register |
| How could work be organized? | Proposed backlog, dependencies, and roadmap |
| How will success be judged? | Observable acceptance criteria and validation plan |
| What may prevent or invalidate the plan? | Risks, assumptions, decisions, and evidence gaps |
| What must a future design phase receive? | Traceability and a reviewed handover, only after gates are met |

Planning defines proposed product and engineering obligations. It does not implement the application or make an unapproved proposal binding.

## 2.3 Product context and intended lifecycle

The intended product is local-first browser automation that can record a supported demonstration, turn it into a reusable structured workflow, execute supported actions deterministically, detect supported failures, propose bounded repairs, require human approval for changed-locator execution, and verify the actual outcome. Approved workflow changes should retain version history. These are planned capabilities; the repository does not establish that they are implemented or validated.

| Intended stage | Planning meaning |
|---|---|
| Record | Capture supported browser interactions within an authorized session, with sensitive-data protections to be specified and validated. |
| Structure | Convert captured events into a validated structured workflow. |
| Manage | Review, edit, and version workflow definitions under rules to be specified. |
| Execute | Run only supported validated operations deterministically. |
| Detect | Identify supported execution failures and preserve useful sanitized diagnostics. |
| Propose | Find eligible alternatives and present a bounded repair proposal. |
| Approve | Obtain genuine human approval before changed-locator execution. |
| Retry | Run an approved repair within limits to be defined and tested. |
| Verify | Check the actual expected result, not merely that an action was issued. |
| Evolve | Preserve approved improvements and workflow history. |

Phase 002 plans what outcomes and limits are required. It does not select the implementation architecture; that is a later lifecycle activity subject to its entry gate.

## 2.4 Why planning is needed

The concept combines recording, structured workflows, deterministic execution, failure handling, repair proposals, permissions, privacy, and outcome verification. Without clear requirements and evidence boundaries, implementation could expand beyond the MVP, treat an attempted action as success, depend on optional AI, or allow a repair to run without informed approval. Planning artifacts should support an actual product decision, engineering task, validation procedure, or governance obligation; documentation volume alone is not a success measure.

## 2.5 Source authority and decision basis

Use records according to their recorded status. The [source register](../master/MASTER_SOURCE_REGISTER.md), [requirements register](../phase-001-understand/REQUIREMENTS_REGISTER.md), [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md), and [owner decision record](../../evidence/000-setup/OWNER_DECISION_CONFIRMATION_2026-12-14.md) remain controlling repository references.

| Source or decision | Permitted use in this draft | Limit that remains |
|---|---|---|
| Handbook V3.0 | Owner confirmed the exact 21-page PDF complete and authoritative on 2026-12-14; recorded SHA-256 matches. Use it for source reconciliation. | Requirement and architecture content is not automatically project-approved. Visual rendering was not performed; preserve documented source conflicts. Competition rules are separate. DEP-001 source identity/authority is resolved; this does not close all requirements consistency work. |
| MNR work units | Owner accepted MNR-001–MNR-030 as Handbook work-unit labels and approved fractional tracker labels as organizational subdivisions with a topic-level administrative crosswalk. | The mapping is not one-to-one. Preserve historical titles, task conflicts, and HRC records; do not invent original subtask IDs or criteria. DEP-013 approval is limited to the administrative crosswalk. |
| Handbook FR/NFR register | Analyze source IDs FR-01–FR-12 and NFR-01–NFR-07 as source-derived candidate requirements with their cited pages. | Detailed wording, applicability, classification, acceptance, and approval remain open. Do not silently map them to a different ID set. |
| Interim BASE requirements | Retain BASE-01–BASE-15 as administrative labels from owner-supplied instructions. | They are not original Handbook or MNR IDs. |
| MNR-003.10 MVP work | Use the repository's 45-row candidate inventory and related evidence as a conditional recommendation. | No validated user need, feasibility/safety conclusion, approved priorities, or scope freeze. |
| Phase 001 evidence | Carry forward documented research, experiments, limitations, and open items. | Founder workflow/baseline and participant findings are absent; P-EXP-001–012 are NOT RUN; safety is 0/70 executed; defects are NOT ASSESSED. |
| Competition | Carry the owner-supplied scoring framework only as conditional context. | DEP-003: exact event edition, rules, eligibility, dates, and deliverables remain unverified. |
| Owner decisions | Use scoped decisions: Handbook authority, MNR crosswalk, Python 3.14.7 as candidate, MIT for original owner-authored software, and provisional MANORAX name. | Candidate Python is not a compatibility lock or installation authorization. MIT intent does not settle third-party/assets or publication. No brand clearance or commercial deferral is approved. |

### Phase 002 source work units

| Work unit | Source description / planning role |
|---|---|
| MNR-004 | Draft PRD, SRS, and acceptance criteria; Phase 002 analysis may organize related requirements and scope content. |
| MNR-005 | Plan backlog, evidence template/strategy, Git workflow, and CI scaffold. Preparing proposed content does not create live GitHub artifacts, configure CI, or authorize implementation. |

The owner-supplied 12-row MNR-004.01–.06 and MNR-005.01–.06 breakdown may be used as **proposed organizational subdivisions**, not as Handbook identifiers or newly approved task definitions. Reconcile it with the approved topic-level crosswalk and preserve HRC conflicts before treating assignments or criteria as settled.

## 2.6 Proposed task organization

| Proposed subdivision | Draft purpose | Conditional treatment |
|---|---|---|
| MNR-004.01 | PRD | Draft product problem, users, value, goals, scope, assumptions, and evidence status. |
| MNR-004.02 | SRS | Draft verifiable behavior and constraints, preserving source identifiers. |
| MNR-004.03 | Functional requirements | Reconcile source requirements and capability gaps. |
| MNR-004.04 | Nonfunctional requirements | Define categories and propose measurable targets only when justified. |
| MNR-004.05 | Use cases and user stories | Distinguish hypotheses from actual user findings. |
| MNR-004.06 | MVP scope | Prepare candidate scope and freeze-readiness review; do not freeze. |
| MNR-005.01 | Development backlog | Prepare dependency-aware candidate work items; the proposed 30-day horizon is not validated. |
| MNR-005.02 | GitHub milestone/issue preparation | Draft content only; external creation/configuration requires separate authorization. |
| MNR-005.03 | Risk register | Reuse and reconcile existing project risks rather than creating competing risk systems. |
| MNR-005.04 | Requirements traceability | Map source/user need through requirement, proposed work, acceptance, and eventual evidence. |
| MNR-005.05 | Acceptance criteria | Define observable scenarios; execution remains NOT_RUN until performed. |
| MNR-005.06 | Evidence strategy | Use central evidence registers and capture actual tool/model/effort where exposed. |

The exact fractional labels and task titles above are proposed subdivisions. A two-day allocation to MNR-004 and MNR-005 is inherited roadmap context, not a validated estimate or owner capacity commitment.

## 2.7 PRD and SRS content expectations

The **PRD** should explain product identity, summary, vision, evidence-supported problem, objectives, target users, needs, value proposition, scope, user journey, candidate success measures, assumptions, constraints, risks, dependencies, release intent, and review/approval state. It must not claim validated demand or productivity gains while founder/user evidence is missing.

The **SRS** should state purpose, scope, terminology, product context, user classes, functional and nonfunctional requirements, interfaces at the requirements level, workflow/execution/repair/verification behavior, security and privacy constraints, data obligations, error handling, assumptions, acceptance, traceability, and approval state. Detailed API routes, database structures, component contracts, ranking algorithms, and technical architecture are outside requirements drafting and must not be smuggled in as approved design.

PRD statements describe user/product outcomes; SRS statements describe required software behavior. For example, a PRD may express the need to recover a supported workflow failure. An SRS candidate may require detection, explanation, a bounded proposal, and blocking changed-locator execution until approval. Acceptance evidence must then show those conditions and independently verify the expected outcome. This is illustrative only.

## 2.8 Requirements identity and consistency

The supplied material contains a second functional requirement scheme FR-001–FR-012 (record, create, execute, detect, discover alternatives, propose repair, validate outcomes, human approval, version, rollback, monitor, permissions). The repository Handbook register uses FR-01–FR-12 with distinct preserved source descriptions; for example, FR-03 is workflow CRUD/versioning in the Handbook register, while the supplied FR-003 describes execution. Therefore the schemes must not be treated as equivalent by number.

Create a semantic crosswalk that records each exact source, identifier, wording, overlap, gap, conflict, proposed disposition, and approval state. No ID renumbering, replacement, or new requirement is approved here. The supplied list also identifies workflow editing/management as P0 without a separately named matching FR in its FR-001–FR-012 scheme; assess coverage explicitly rather than assuming it is covered.

Nonfunctional categories such as security, privacy, reliability, determinism, performance, maintainability, usability, accessibility, recoverability, compatibility, auditability, and reproducibility are useful analysis headings, not new approved NFR IDs. Reconcile them with Handbook NFR-01–NFR-07. Do not invent numerical targets, repair thresholds, or productivity claims; propose targets only with rationale, measurement method, and owner review.

## 2.9 Candidate MVP and scope conflict

The supplied Phase 002 text describes 23 candidate capability rows (12 P0, 6 P1, 5 P2) with local P0-01/P1-01/P2-01 labels. The Phase 001 repository contains a separate 45-row MNR-003.10 candidate inventory (20 P0 candidates, 10 P1 candidates, 15 future candidates) using other IDs. Neither set is an approved MVP baseline, and they differ in count, granularity, and classification. Preserve both and produce a row-level reconciliation before recommending a single candidate scope.

The 23-row proposal includes recording, structured workflow generation, editing/management, deterministic Playwright execution, monitoring, failure detection, selector alternatives, repair proposals, outcome validation, human approval, versions/rollback, and security/permissions as P0; scheduling, AI assistance, analytics, notifications, templates, and import/export improvements as P1; desktop/mobile, collaboration, cloud fleets, and a marketplace as P2. These are proposal contents only. The existing repository inventory is more granular and contains separate safety, isolation, origin, verification, and runnable-release items; consult it rather than losing those distinctions.

Candidate scope principle: deterministic, validated core behavior must not depend on optional AI. Preserve permission, privacy, human approval, bounded operations, and actual outcome verification as requirements candidates. P0/P1/P2 labels and feature IDs remain proposed pending evidence reconciliation and explicit owner approval; do not freeze scope in this draft.

## 2.10 Use cases, user stories, backlog, and acceptance

The supplied 12 proposed use cases cover recording, workflow generation/editing, execution/monitoring, supported failure detection, repair proposal review/approval, outcome verification, version history/rollback, and permissions. Proposed IDs UC-001–UC-012 are administrative labels. User stories and use cases must be labeled hypothetical unless supported by actual research. The repair-review story in the supplied material is an illustrative hypothesis, not a participant quote or validated need.

Backlog candidates should capture stable proposed ID, title, description, lifecycle phase, product priority, separate execution urgency, dependencies, requirement references, expected artifacts, acceptance criteria, estimate with basis, intended Codex capability, validation, evidence, actual status, and approval state. Estimates and dates must remain unset where there is no evidence. Resolve the existing priority-classification conflict before external issue creation.

Acceptance criteria must be observable and tied to outcomes. For example, a controlled synthetic workflow that downloads a CSV should be checked for expected file provenance and content against an independently defined oracle; button-click success alone is insufficient. This is an acceptance scenario proposal, not a test result or authorization to execute it.

Traceability should connect source/user evidence → requirement → use case → candidate backlog item → later design artifact → acceptance/test → actual evidence and Git reference. Future design, implementation, test, and commit fields remain planned/unassigned until those artifacts genuinely exist.

## 2.11 Risks, inputs, and dependencies

Phase 002 should reference the existing [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md), [MVP risk register](../phase-001-understand/MVP_RISK_REGISTER.md), HRC records, and phase entry criteria; it should not assert that this section closes any dependency.

| Dependency | Current status from register | Planning implication |
|---|---|---|
| DEP-001 Handbook authority | RESOLVED for source identity/authority by owner decision; residual conflicts tracked separately. | Use verified source; continue requirements reconciliation. |
| DEP-002 Phase 000 acceptance | OPEN. | Formal phase gate remains blocked. |
| DEP-003 competition requirements | OPEN; edition/rules not verified. | No competition schedule or compliance claim. |
| DEP-004 environment | IN_PROGRESS; Python 3.14.7 is a candidate; persistent setup and gates incomplete. | Do not infer installation/compatibility approval. |
| DEP-005 Git/GitHub | PARTIALLY_VERIFIED; live refs read, local main stale, identity/settings unverified. | Do not infer account identity or complete Git readiness. |
| DEP-006 Project configuration | OWNER_VERIFICATION_REQUIRED. | Owner evidence required. |
| DEP-007 GitHub Projects | BLOCKED. | Draft proposed content only. |
| DEP-008 brand availability | OPEN; MANORAX remains provisional. | No clearance or commercial deferral claim. |
| DEP-009 licensing | OWNER_APPROVED, scoped to original owner-authored software. | Third-party/asset rights and publication remain separate. |
| DEP-010 brand rights/accessibility | OPEN. | Keep rights and contrast issues visible. |
| DEP-011 source/documentation integration | PARTIALLY_VERIFIED. | Preserve source conflicts and reconcile. |
| DEP-012 historical evidence | OPEN. | Preserve unknown model/session metadata; do not reconstruct. |
| DEP-013 MNR mapping | OWNER-APPROVED for administrative topic-level crosswalk, not one-to-one. | Use approved limits; preserve item-level conflicts. |
| DEP-014 founder problem/workflow | OPEN; input pending. | Do not claim validated problem, baseline, or productivity. |

Other required planning inputs include actual user/research findings, manual baseline, feasibility results, safety results, an evidence-supported MVP recommendation, and a reviewed Phase 001 handover. Current Phase 001 records state personal workflow/baseline and participant findings absent, P-EXP-001–012 NOT RUN, safety 0/70 executed, and defects NOT ASSESSED. Do not fill these gaps with assumptions.

## 2.12 Proposed Phase 002 planning deliverables

The supplied list of eleven deliverables is treated as a proposed Phase 002 output inventory, subject to reconciliation with the owner-supplied specification and canonical repository structure:

| Proposed deliverable | Proposed responsibility |
|---|---|
| PRD.md | Product context, problem evidence, users, outcomes, scope, assumptions |
| SRS.md | Traceable functional and nonfunctional behavior/constraints |
| USER_STORIES.md | User-centered candidate needs with evidence status |
| USE_CASES.md | Scenarios, alternatives, failure and outcome conditions |
| MVP_SCOPE.md | Reconciled candidate scope, exclusions, deferred items, approval state |
| ACCEPTANCE_CRITERIA.md | Observable requirement/task acceptance and planned validation |
| REQUIREMENTS_TRACEABILITY.md | Source-to-requirement-to-work-to-validation mapping |
| RISK_REGISTER.md | Reconciled project risks, owners, actions, evidence and state |
| PRODUCT_BACKLOG.md | Proposed dependency-aware implementation work |
| PHASE_002_REPORT.md | Actual planning outcomes, validation, limitations, unresolved items |
| HANDOVER.md | Phase review and next-phase readiness recommendation, not automatic authorization |

Evidence collection should use the existing central evidence registers, with cross-references rather than duplicate logs. These file names and ownership assignments remain proposals until checked against `DOCUMENTATION_INDEX.md` and approved planning requirements. Creating GitHub milestones/issues or configuring CI is not implied.

## 2.13 Proposed roadmap and lifecycle relationship

The supplied 30-day alignment maps Phase 000 to setup before/around Day 1; Phase 001 to Days 1–3; Phase 002 to Days 4–5 (MNR-004/005); Phase 003 to Days 6–8; Phase 004 to Days 9–19; Phase 005 to Days 20–23; Phase 006 to Days 24–25; Phase 007 to Days 26–27; Phase 008 to Day 28; and Phase 009 to Days 29–30 (MNR-029/030). Treat this solely as a proposed roadmap index. It is not a verified event calendar, realistic estimate, current progress report, or authorization for subsequent phases.

The lifecycle distinction is: Phase 001 gathers problem and feasibility evidence; Phase 002 plans required outcomes and work; later design translates approved requirements into technical decisions; build implements; test verifies; review evaluates; deployment establishes a runnable release; automation makes engineering processes repeatable; final submission assembles genuine product and lifecycle evidence. No later-phase status is advanced by this section.

## 2.14 Proposed objectives and completion criteria

The supplied OBJ-P02-01–OBJ-P02-12 (product definition, functional/nonfunctional requirements, user interactions, MVP boundaries, optional/future scope, backlog, risks, acceptance, traceability, evidence strategy, and handover preparation) are proposed administrative objective labels, not Handbook IDs. They may guide planning content but are not approved criteria.

Likewise, the supplied P02-DOD-01–P02-DOD-20 are proposed administrative completion-check labels only. Before adopting them, reconcile them with the actual handover protocol and authoritative acceptance sources. Candidate completion evidence includes reviewed requirements, owner-approved scope and criteria, traceability, actual validation records, truthful Codex evidence, risks/limitations, and an authorized handover decision. No criterion is marked complete merely because a document is drafted.

## 2.15 Codex and evidence discipline

Codex may support workspace inspection, source reconciliation, requirements analysis, scenario drafting, risk analysis, traceability, documentation edits, and relevant documentation validation under current authorization. Select model and reasoning effort appropriate to each actual task; recommendations are not evidence of what ran. Record actual model/effort when exposed, otherwise `not exposed`/`unknown`, and state `not run` when no validation occurred. Preserve prompt reference, tools, files, actual checks, outcomes, limitations, sanitized artifacts, and genuine commit SHA only if one exists. This section itself does not claim model metadata or validation that was not captured.

## 2.16 Conditional execution boundaries

| Activity | Current status |
|---|---|
| Analyze/reconcile existing requirements and draft planning content | Within conditional planning authorization, subject to repository governance |
| Draft PRD/SRS, use cases, user stories, proposed MVP/backlog, risks, traceability, acceptance | Planning only; not approved baseline |
| Final requirement approval / MVP freeze | Pending / not authorized |
| Production architecture, application implementation, or tests of unimplemented functionality | Not authorized by conditional planning status |
| Actual GitHub issue/milestone/project changes | Separate authorization required |
| Repository modifications | Follow applicable repository Gate B approval requirement; this request authorizes drafting this planning artifact only, not unrelated edits |
| Git staging/commit and push | Separate Gate C / Gate D approval required |
| Formal Phase 000 acceptance, Phase 001 closure, Phase 002 entry/completion | Not authorized; applicable gates remain controlling |

Conditional preparation does not waive any mandatory blocker or handover criterion. Keep all SET-001 through SET-015 open where records say open, including the SET-005 handbook blocker status only as recorded by current SET status (do not infer all SET tasks closed from DEP-001 source confirmation).

## 2.17 Planning quality rules

Label statements as source-derived, observed, analyzed, proposed, owner-approved, or unresolved. Preserve original identifiers and exact source references; distinguish administrative labels from original IDs. Link each candidate requirement to source, rationale, risk, and proposed evidence. Acceptance criteria must be testable, while execution stays NOT_RUN until genuinely performed. Record conflicts rather than silently selecting one version. Keep estimates, success metrics, deadlines, user findings, and compatibility claims unset unless supported. A draft's completeness is not accuracy, approval, validation, or phase completion.

## 2.18 Section 2 assessment

| Area | Draft status |
|---|---|
| Phase purpose, context, lifecycle position, and authority | Drafted; formal entry remains NO-GO |
| Owner decisions and source status | Corrected to current records and limited to their approved scope |
| MNR-004/005 task organization | Proposed subdivision only; no new Handbook IDs claimed |
| Requirements and NFR identity | Conflicts preserved; crosswalk still required |
| MVP inventories | 23-row proposal versus 45-row repository inventory remains unreconciled; no freeze |
| Input and dependency status | Carried from current dependency/phase records; no closure claimed |
| Outputs and roadmap | Proposed inventory/schedule only; names, dates, effort, and authorization require review |
| Actual execution/validation | No new application test or phase validation claimed by the source material |
| Formal Phase 002 entry/completion | NOT MET / NOT AUTHORIZED |

**Section status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** It is broad enough to organize the next Phase 002 planning work, but it is not a complete accurate approved planning baseline. Open decisions and source conflicts must be reconciled with evidence and owner approval before the plan is frozen or used to authorize implementation.
