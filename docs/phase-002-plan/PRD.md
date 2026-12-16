# MANORAX — Product Requirements Document

## Document control

| Field | Value |
|---|---|
| Document ID | `MANORAX-PRD-001` — proposed document label |
| Version | 0.1.0-draft |
| Status | DRAFT — CONDITIONAL PLANNING; owner review pending |
| Product | MANORAX (display name Manorax), provisional name |
| Full title | Manorax — Intelligent Self-Healing Automation Platform |
| Tagline | Automate once. Evolve forever. |
| Phase/task | Phase 002 — Plan / MNR-004.01 (owner-supplied administrative subdivision) |
| Document owner | Project owner |
| Prepared | 2026-12-15 (Asia/Calcutta) |
| Approval | Not approved; not a requirements baseline or MVP freeze |
| Source snapshot | Workspace revision `eeea29fdd9bd0c7fbcd5ac8a4e19f76b22b3aa7a` at task inspection; working-tree changes also inspected |

> **Lifecycle status:** Conditional Phase 002 planning is authorized. Formal Phase 002 entry remains NOT MET / NO-GO, Phase 001 remains open, and the Phase 000 acceptance gate remains unresolved. This PRD is a proposed product document for owner review; it does not authorize implementation, formal progression, or scope freeze.

## 1. Executive summary

MANORAX is a proposed local-first browser automation product intended to help an authorized user turn supported browser demonstrations into reusable structured workflows, execute supported workflows predictably, identify eligible failures, review bounded repair proposals, verify actual outcomes, and preserve workflow history.

The central product hypothesis is that some people who repeat permitted browser tasks may benefit from reusable workflows with clear run state, controlled recovery, and explicit outcome checks. The founder’s actual problem and workflow are not established; user demand, product value, technical feasibility, and measurable benefit remain unvalidated. The product is not evidenced as implemented.

This document records candidate product direction and scope inputs. It preserves the two unreconciled scope inventories, separate functional-requirement namespaces, open dependency/conflict records, and all approval limits. The PRD can inform MNR-004.02 (SRS) after review; it is not itself the detailed software specification.

## 2. Product identity

| Attribute | Current project record |
|---|---|
| Name | MANORAX (display name Manorax); provisional under ADR-0001 |
| Full title | Manorax — Intelligent Self-Healing Automation Platform |
| Tagline | Automate once. Evolve forever. |
| Product direction | Local-first browser workflow automation with bounded, user-controlled recovery proposals |
| Philosophy | Record. Execute. Heal. Evolve. |
| Commercial/legal status | No trademark, domain, store, or commercial clearance claim; DEP-008/DEP-010 remain open |

The name and identity statements are governed by [ADR-0001](../decisions/ADR-0001-PROVISIONAL-NAME.md), the current owner decision record, and the dependency register. No brand etymology or commercial right is asserted.

## 3. Product background and motivation

The project proposes a controlled automation lifecycle rather than unrestricted autonomous browsing: capture supported actions, represent them as validated workflows, run supported actions deterministically, report actual state, classify eligible failures, present bounded repair choices for human review, verify the intended result, and retain accepted workflow revisions.

Potential motivations include reducing repeated setup, making failures easier to understand, managing workflow changes, and avoiding false success claims. These are product hypotheses. No founder task, user study, measured baseline, or delivered benefit supports them yet.

## 4. Problem statement

**Problem hypothesis:** People who perform recurring, authorized browser tasks may repeat navigation and input work and may need to diagnose automation failures when supported page structures change. They may also lack a clear way to distinguish an attempted action from a verified task outcome. The extent, frequency, severity, and affected user groups are unknown.

MANORAX proposes to investigate whether supported demonstration capture, reusable structured workflows, predictable execution, bounded failure handling, human review of changed behavior, and independent outcome checks can address a specific recurring task while preserving user control and data protection.

This is not a validated founder problem, participant finding, market statement, or product-market-fit claim. The [founder problem record](../phase-001-understand/problem-definition/FOUNDER_PROBLEM_RECORD.md) records no confirmed personal workflow; DEP-014 remains open.

## 5. Evidence and problem-validation status

| Evidence area | Current recorded status | What this PRD may say |
|---|---|---|
| Founder’s actual recurring browser task | Not established; DEP-014 open | Treat the problem as a hypothesis; do not name a personal task |
| Manual time/error baseline | No actual trials or measurements recorded | No savings, rate, or productivity claim |
| Participant research | No analyzed participant findings established | Personas and needs remain hypotheses |
| Target-user fit | Desk analysis and hypothetical segment/persona material only | Use candidate user groups for future validation |
| Market opportunity | Nine opportunity hypotheses remain unvalidated | No market-size, demand, or product-market-fit claim |
| Competitor review | Dated public-source review; no hands-on trials or comparative ratings | Describe documented overlap with source/date limits; do not claim superiority or uniqueness |
| Technical feasibility | Inconclusive; mapped P-EXP-001–012 are NOT RUN | Do not say product feasibility is demonstrated |
| Safety testing | 0/70 planned safety cases executed; no conclusion | State safety expectations as proposed, not verified controls |
| Software/product implementation | No MANORAX production functionality evidenced | Use planned/proposed language |

The W-01 report-download/CSV scenario is a synthetic technical demonstration candidate, not the founder’s confirmed workflow. See the [personal workflow register](../phase-001-understand/PERSONAL_WORKFLOW_REGISTER.md), [baseline measurement](../phase-001-understand/BASELINE_MEASUREMENT.md), [user research findings](../phase-001-understand/USER_RESEARCH_FINDINGS.md), [market-gap analysis](../phase-001-understand/MARKET_GAP_ANALYSIS.md), [feasibility study](../phase-001-understand/FEASIBILITY_STUDY.md), and [safety report](../phase-001-understand/SAFETY_VALIDATION_REPORT.md).

## 6. Product vision

**Proposed vision:** Make supported browser workflows reusable and adaptable while keeping people informed and in control of consequential changes and outcomes.

This is a planning statement, not an approved organizational vision or evidence of market need.

## 7. Product mission

**Proposed mission:** Explore a local-first product that captures supported browser demonstrations, turns them into validated workflows, executes within explicit boundaries, proposes controlled recovery for eligible failures, and checks actual results.

The mission describes intended product work. No listed capability is claimed as available or verified.

## 8. Product principles

The following principles are proposed and must be reconciled with approved source requirements:

1. **Evidence-first:** label facts, owner statements, hypotheses, and unknowns separately.
2. **Deterministic-first:** keep mandatory supported operation independent of optional AI.
3. **Local-first:** keep the proposed core local; any network/data flow must be explicit and justified.
4. **Human-controlled:** suggestions do not grant permission; eligible changed behavior requires an actual human decision.
5. **Safety-first:** validate structured inputs, enforce supported operations and permissions, bound work, and fail safely.
6. **Outcome-driven:** determine success from observed expected results, not from command issuance or action completion alone.
7. **Privacy-preserving:** minimize and protect sensitive data in capture, storage, logs, and evidence.
8. **Traceable:** associate workflows, runs, decisions, and evidence with truthful identifiers and status.
9. **Maintainable:** prefer scoped, reviewable behavior over speculative infrastructure.
10. **MVP-focused:** keep optional and future capabilities from becoming hidden mandatory dependencies.

## 9. Product objectives

Objectives below are proposed product outcomes, not approved OKRs or achieved results.

| Objective | Intended outcome | Measurement direction |
|---|---|---|
| Reuse supported browser tasks | A user can create and later select a valid workflow | Valid workflow creation and retrieval against approved scenarios |
| Execute predictably | Supported steps produce truthful, bounded run state | Repeated controlled fixture runs with step and terminal outcomes |
| Recover with control | Eligible failures lead to understandable proposals, not silent changes | Labeled failure/repair scenarios; verify rejection and approval boundaries |
| Verify task results | Incorrect or missing expected outputs are not reported as success | Positive and negative independent outcome assertions |
| Preserve safe user control | Unauthorized actions and sensitive-data exposure are prevented | Security-negative checks and privacy review |
| Learn whether the product matters | Establish whether a real user problem and value exist | Genuine founder/user evidence and comparable baseline only when authorized |

## 10. Target users

No target segment is validated. Current repository analysis supplies research hypotheses only.

| Candidate user group | Hypothesized need | Evidence/status limit |
|---|---|---|
| People who personally repeat browser-based report or data tasks | Reuse permitted steps and check the requested output | W-01-inspired hypothesis; not confirmed personal use or participant evidence |
| Developers and QA practitioners | Repeat supported browser checks and understand automation failures | Candidate segment from desk analysis; actual workflows and need unvalidated |
| Students and freelancers with recurring browser activities | Reuse simple supported procedures and inspect results | Hypothesis only; no demand or usability evidence |
| Operations or small-team users | Repeat bounded administrative workflows | Later research candidate; collaboration/enterprise requirements not in initial scope |

These categories must not be treated as personas of actual individuals. See [target-user analysis](../phase-001-understand/TARGET_USER_ANALYSIS.md), [user segments](../phase-001-understand/USER_SEGMENT_REGISTER.md), and [hypothetical personas](../phase-001-understand/USER_PERSONAS.md).

## 11. User needs and pain-point hypotheses

Potential needs to validate include:

- Capture only the browser activity a user intends and is authorized to automate.
- Inspect and manage a reusable workflow rather than treating a recording as opaque.
- Understand whether each step ran, failed, was cancelled, or remains uncertain.
- See why a supported failure occurred and what a proposed repair would change.
- Retain the choice to approve or reject a specific eligible repair.
- Know whether the intended result was actually produced and whether it is correct.
- Preserve prior workflow versions and inspect history.
- Keep sensitive information protected and the mandatory core independent of external AI.

These are candidate needs derived from project materials, not confirmed user statements. Reconcile them with the [user-needs matrix](../phase-001-understand/USER_NEEDS_MATRIX.md) and approved requirements after evidence and owner review.

## 12. Jobs-to-be-done hypotheses

Illustrative research prompts, not participant quotations:

- When I repeat a permitted browser task, I want a reusable workflow so I can avoid recreating the same supported steps.
- When an eligible browser change breaks a workflow, I want to understand the failure and review a bounded proposal before changed behavior runs.
- When an automation finishes, I want an independent check of the expected result so I can distinguish verified completion from attempted actions.
- When a workflow changes, I want its previous versions retained so I can inspect or restore an earlier definition.

Test these prompts against actual tasks and contradictory evidence; do not present them as validated jobs.

## 13. Existing alternatives

Repository competitor work is a dated desk review of public vendor documentation, not a hands-on product comparison. It records overlap in browser automation, recording/replay, workflow management, locator recovery, approval, assertions, local execution, or history across several products. It does not establish actual efficacy, comprehensive feature absence, comparable quality, price/value, or user preference.

The review includes Microsoft Power Automate, UiPath, Selenium IDE, Bardeen, two separately described Browserflow surfaces whose relationship was not established, Tricentis Testim, and n8n. Refer to [competitor analysis](../phase-001-understand/COMPETITOR_ANALYSIS.md), [comparison matrix](../phase-001-understand/COMPETITOR_COMPARISON_MATRIX.md), and [research limitations](../phase-001-understand/COMPETITOR_RESEARCH_LIMITATIONS.md) for source-specific qualifications. Product capabilities and commercial terms may change; no new market research was conducted for this PRD.

## 14. Market opportunity hypotheses

The repository contains nine candidate opportunity hypotheses, with no validated ratings. Potential research questions include whether a specific user needs a single controlled local workflow lifecycle; whether reviewable recovery and explicit result checks address an observed pain; and whether privacy, supportability, or maintenance needs justify a dedicated product.

Do not infer market size, growth, willingness to pay, purchase intent, demand, or a validated gap. See the [opportunity register](../phase-001-understand/OPPORTUNITY_REGISTER.md) and [market-gap analysis](../phase-001-understand/MARKET_GAP_ANALYSIS.md).

## 15. Product value proposition

**Proposed value proposition:** Help a user create reusable workflows from supported browser demonstrations, execute supported steps predictably, review eligible recovery proposals, and verify actual outcomes while preserving user control.

This value is unmeasured and unvalidated. No quantified time savings, error reduction, cost advantage, ease-of-use claim, or superior safety claim is made.

## 16. Product differentiation hypotheses

Possible hypotheses for future evidence include the fit of a bounded local-first lifecycle, proposal-specific human control, and independent task-outcome verification. Competitor documents already describe overlapping features and combinations. The available review does not support a claim that any individual feature or the overall concept is unique, better, safer, faster, or cheaper. See [product positioning](../phase-001-understand/PRODUCT_POSITIONING.md).

## 17. Product overview

The proposed product centers on a local user and a bounded browser context. A user records supported actions, inspects a structured workflow, defines an expected outcome, authorizes a run, observes its state, reviews eligible recovery proposals if a supported failure occurs, decides whether to approve, and checks the actual result. Validated workflow revisions and run evidence may be retained under requirements to be specified.

The product must not equate a successful browser interaction with successful task completion. A run with missing, malformed, stale, or incorrect expected output is not a verified success. Detailed state behavior, schemas, limits, and interfaces belong in the SRS/design work after applicable gates.

## 18. Conceptual product modules

The names below are source-proposed conceptual groupings, not approved software components, service boundaries, or architecture.

| Conceptual name | Intended product responsibility |
|---|---|
| Recorder | Capture supported browser interactions within an authorized scope |
| Studio | Create, inspect, edit, and manage workflows |
| Engine | Execute validated supported workflow operations |
| Heal | Diagnose supported failures and prepare bounded repair proposals |
| Shield | Enforce permissions, safety boundaries, and approval constraints |
| Verify | Check actual outcomes against expected conditions |
| Vault | Preserve local workflow/version data under approved protection rules |
| Monitor | Present truthful execution state and sanitized diagnostics |

The Handbook’s module, technology, and architecture descriptions remain proposals. Architecture approval is not part of this PRD or Phase 002 conditional planning.

## 19. End-to-end product lifecycle

Proposed lifecycle, subject to SRS and design reconciliation:

1. Record supported actions in an explicitly authorized browser context.
2. Normalize and validate a structured workflow.
3. Inspect, edit, organize, and version the workflow under defined rules.
4. Define an expected outcome independently from the actions.
5. Validate permissions, workflow version, and run context before execution.
6. Execute supported operations with bounded resources and truthful step/run status.
7. Detect and classify supported failures; distinguish unrelated permission, authentication, or network conditions.
8. Discover candidate alternatives only for eligible failures and abstain when ambiguous.
9. Present a bounded, explained repair proposal without applying or executing it.
10. Obtain genuine, current, proposal-specific human approval before changed-locator execution.
11. Verify the actual expected outcome and report the observed result accurately.
12. Preserve approved workflow changes as new versions without rewriting history.
13. Permit controlled restoration of an earlier version, subject to authorization and traceability.

Every capability is planned and unverified. Retry, concurrency, cancellation, expiry, persistence, and resource details remain for requirements/design reconciliation.

## 20. High-level user journeys

### Journey A — Create and reuse a workflow

An authorized user starts a supported recording, pauses/resumes or stops capture, reviews the generated structured workflow, corrects eligible details, defines an expected outcome, saves an identifiable version, then later selects that workflow for a permitted run. The product reports validation failures and prevents unsupported definitions from running.

### Journey B — Execute and verify

The user selects a valid workflow/version and authorized context. The product checks preconditions and permissions, executes supported steps, exposes actual progress, and evaluates expected outcomes. It reports verified success only when the configured independent checks pass; otherwise it reports the actual failure or uncertain state.

### Journey C — Review an eligible repair

After an eligible supported failure, the product explains the observed failure and bounded candidate evidence. It does not modify or execute changed behavior automatically. The user may reject or approve the exact eligible proposal; stale, duplicate, mismatched, or absent approval cannot authorize a changed-locator operation. The resulting run must still pass outcome verification.

### Journey D — Inspect or restore history

A maintainer inspects sanitized workflow/run history and selects a prior workflow revision. Restoration creates a controlled, traceable state change; it does not erase historical versions or reuse old repair approval.

These are proposed flows, not implemented user journeys or validated usability findings. See the [user-story/use-case draft](PART_B_SECTION_08_USER_STORIES_AND_USE_CASES.md) for candidate scenarios.

## 21. Mandatory MVP capabilities — P0 candidates

The owner-supplied 12-item P0 set is a candidate inventory, not an approved baseline. P0 labels are administrative proposals, not Handbook IDs. The separate 45-row repository inventory remains unreconciled.

| Proposed ID | Capability candidate | Product-level intent | Provisional supplied FR reference |
|---|---|---|---|
| P0-01 | Browser action recording | Capture supported authorized actions with pause/stop and sensitive-data boundaries | FR-001 |
| P0-02 | Structured workflow generation | Produce a reusable, validated workflow from supported input | FR-002 |
| P0-03 | Workflow editing and management | Inspect/list/manage workflows; validate changes and preserve history | FR-002/FR-009; coverage gap open |
| P0-04 | Deterministic workflow execution | Execute validated supported steps within permissions and report actual state | FR-003 |
| P0-05 | Execution monitoring | Show truthful step, run, failure, cancellation, approval, and verification state | FR-011 |
| P0-06 | Failure detection | Classify supported failures and separate unrelated failures | FR-004 |
| P0-07 | Alternative selector discovery | Identify eligible alternatives and abstain on ambiguity | FR-005 |
| P0-08 | Bounded repair proposals | Explain a proposed change without applying it before approval | FR-006 |
| P0-09 | Outcome validation | Check actual outcomes against independent expectations | FR-007 |
| P0-10 | Human approval | Require genuine proposal-specific approval before changed behavior executes | FR-008 |
| P0-11 | Workflow history and rollback | Preserve versions and support controlled restoration | FR-009/FR-010 |
| P0-12 | Security and permissions | Prevent unauthorized origins/actions and protect sensitive information | FR-012 and cross-cutting NFRs |

FR references in the final column use the supplied owner FR namespace only and are provisional. Handbook FR-01–FR-12 has different semantics. Workflow editing is not fully covered by the supplied parent list; Handbook FR-11 structured page-data extraction is a separate unresolved issue. No scope or requirement disposition is made here.

## 22. Optional enhancement capabilities — P1 candidates

P1 is optional to implement. If later approved and implemented, applicable safety, privacy, permission, accessibility, verification, and quality controls remain mandatory for that feature.

| Proposed ID | Optional capability | Boundary |
|---|---|---|
| P1-01 | Workflow scheduling | Must preserve permissions, run bounds, concurrency, approval, and outcome verification |
| P1-02 | AI-assisted repair | Advisory only; deterministic eligibility, validation, permissions, human approval, and verification remain independent |
| P1-03 | Advanced analytics | Derive metrics from actual records with explicit definitions and denominators |
| P1-04 | Notifications | Report actual states; cannot approve, authorize, or imply verified success |
| P1-05 | Workflow templates | Create independently validated drafts; no credentials or execution authority |
| P1-06 | Import/export improvements | Validate untrusted content and exclude prohibited sensitive information |

These are not approved for implementation. No AI provider, price, API, schedule semantics, notification channel, or import/export format is selected here.

## 23. Future capabilities — P2 candidates

| Proposed ID | Future capability | Deferred questions |
|---|---|---|
| P2-01 | Desktop automation | Validated need, safe platform interfaces, permissions, and outcome verification |
| P2-02 | Mobile automation | Supported devices, authorization, privacy, and result verification |
| P2-03 | Multi-user collaboration | Identity, isolation, roles, approvals, conflict handling, and audit |
| P2-04 | Cloud execution fleets | Tenant isolation, secrets, network, resource bounds, cancellation, and evidence |
| P2-05 | Workflow marketplace | Publisher integrity, package validation, provenance, permission, and review |

External integrations, enterprise identity, and autonomous-agent concepts appear as additional long-term source topics; they are not added as approved P2 IDs. No P2 capability is authorized for implementation.

## 24. Functional requirements overview

The identifiers below remain in separate source namespaces. This PRD summarizes their topics and points to the [requirements register](../phase-001-understand/REQUIREMENTS_REGISTER.md) and [functional requirements draft](PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md); it does not establish equivalence or replace the SRS.

### Handbook-derived FR-01–FR-12

| Source ID | Register topic summary |
|---|---|
| FR-01 | Record, pause, resume, and stop authorized actions |
| FR-02 | Normalize events; validate workflow schema and imports |
| FR-03 | Create, list, edit, archive, and version workflows |
| FR-04 | Start, observe, and cancel execution with truthful status and cleanup |
| FR-05 | Check explicit outcomes and fail on incorrect/missing results |
| FR-06 | Diagnose eligible locator failures and rank candidates; exclude unrelated failures |
| FR-07 | Explain repair, record decisions, reject stale/duplicate approvals |
| FR-08 | Version validated repairs and support rollback without mutating history |
| FR-09 | Provide run logs, artifact metadata, and sanitized diagnostics |
| FR-10 | Enforce local API/site permissions and reject unauthorized activity |
| FR-11 | Extract structured data only from allowed pages and validate schemas/rows |
| FR-12 | Optional scheduling and AI-assisted proposals; deterministic core independent of AI |

### Owner-supplied FR-001–FR-012

| Source ID | Supplied planning topic |
|---|---|
| FR-001 | Record browser actions |
| FR-002 | Create structured workflows |
| FR-003 | Execute workflows |
| FR-004 | Detect failures |
| FR-005 | Discover alternatives |
| FR-006 | Propose repairs |
| FR-007 | Validate outcomes |
| FR-008 | Human approval |
| FR-009 | Version workflows |
| FR-010 | Rollback |
| FR-011 | Monitor execution |
| FR-012 | Enforce permissions |

The numbers are not interchangeable. The semantic crosswalk is unresolved. Open coverage includes workflow editing/management, import, archive semantics, and structured data extraction. Preserve HRC records and see Sections 3 and 9 of Part B.

## 25. Non-functional requirements overview

Handbook-derived NFRs remain proposals and are not numeric commitments.

| Source ID | Quality topic | PRD-level expectation |
|---|---|---|
| NFR-01 | Local-first operation | Keep mandatory core local-first; explicitly bound network and optional AI use |
| NFR-02 | Bounded operation | Define and enforce approved resource, duration, retry, concurrency, cancellation, and restart behavior |
| NFR-03 | Accessibility | Support keyboard use, visible focus, readable status, and an appropriate review process |
| NFR-04 | Reproducibility | Support a documented, reproducible install with approved/pinned dependencies |
| NFR-05 | Security | Protect secrets; prohibit unrestricted generated code and unauthorized browsing |
| NFR-06 | Traceability | Relate runs, versions, approvals, and audit records accurately |
| NFR-07 | Maintainability | Use reviewable, typed/validated interfaces and regression evidence as later specified |

See the [nonfunctional requirements draft](PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md). Measurements, thresholds, and acceptance methods require justification and review; no NFR is approved or tested by this PRD.

## 26. Product safety requirements

The following safety expectations are proposed and require detailed SRS/design and validation:

- Perform only explicitly authorized operations within supported origin, action, and browser-context boundaries.
- Accept validated structured workflows and a bounded supported-operation set; prohibit unrestricted AI-generated browser code.
- Filter or exclude disallowed sensitive values before persistence; protect diagnostics and evidence.
- Do not invoke selector repair for unrelated authentication, permission, network, or application failures.
- Do not mutate a saved workflow or execute changed-locator behavior before valid human approval for that specific proposal and context.
- Reject missing, stale, duplicate, revoked, or mismatched approvals.
- Treat ambiguous or unsupported states as failure/abstention; do not guess.
- Bound execution and handle cancellation/interruption without blind replay of possibly completed external side effects.
- Verify actual expected results; report missing, stale, malformed, or incorrect results as unsuccessful/unverified.
- Preserve immutable prior workflow history and truthful status.

These are requirements directions, not verified safeguards. No safety case has passed; the Phase 001 register records 0/70 cases executed.

## 27. Human approval and permissions

The proposed user-control model distinguishes permission from approval. System permission determines whether a task/action/origin is allowed at all. A repair approval, if applicable, authorizes only the exact eligible change under its current proposal/context and cannot widen the underlying permission boundary.

The product should explain the failure, proposed change, evidence, uncertainty, and expected impact before the decision. It should record genuine approval/rejection, block execution when the decision is absent or invalid, and recheck relevant permissions before side effects. The identity model, approval expiry/revocation, sensitive-operation classes, and persistence details remain open for requirements/design review. This PRD does not approve enterprise roles or a particular authentication model.

## 28. Workflow outcome validation

The product must distinguish action completion from task completion. For each supported workflow, expected outcomes should be defined independently of the actions that attempt to create them. Validation should inspect actual permitted resulting state or artifacts and reject missing, malformed, stale, unexpected, or incorrect outputs. Evidence should be bound to the actual run/workflow version and sanitized.

CSV output verification is a possible scenario, not proof that structured data extraction (Handbook FR-11) is covered. The extraction/import/archival scope questions remain open.

## 29. Product experience principles

Proposed user experience qualities:

- Clear recording state and supported-action boundaries.
- Reviewable workflow structure and meaningful validation errors.
- Visible actual step/run states, cancellation, interruption, approval, and verification status.
- Repair proposals that identify what failed and what could change, with uncertainty shown.
- Explicit distinction among successful action, verified outcome, failed run, and unknown/incomplete state.
- Accessible critical controls with keyboard operation, visible focus, and understandable labels/status.
- No hidden approval, permission, external AI, or publication behavior.

These are planning expectations, not usability findings, design specifications, or accessibility audit results.

## 30. Product scope and non-goals

### Candidate initial-release scope

The proposed focus is a local-first browser workflow lifecycle within a narrow, explicitly supported environment and operation set. The source register summarizes a proposed browser extension/top-level DOM boundary, supported deterministic actions, a separate execution context, one active run, local installation, and controlled demonstration sites. Exact browser/version support, action inventory, runtime contracts, installation target, concurrency values, and architecture remain unresolved. These are not approved commitments.

### Candidate non-goals/exclusions for review

- General-purpose autonomous web browsing or unrestricted AI-generated browser code.
- Universal support for websites, actions, or recovery from every failure.
- Unauthorized origins/actions, credential capture, CAPTCHA bypass, or prohibited payment actions.
- Silent changed-locator execution, unbounded retries, or claiming success without outcome evidence.
- Required external AI for mandatory core operation.
- Desktop, mobile, collaboration, cloud fleets, and marketplace in the initial candidate scope.
- P1/P2 capabilities becoming implicit prerequisites for P0.

The exact boundary must be reconciled with the competing candidate inventories and approved requirements before scope freeze.

## 31. Success metrics and KPIs

No baseline or target is approved or measured. The following are proposed metric definitions for future method review; targets are TBD until evidence, sample, denominator, and test conditions are approved.

| Metric area | Candidate definition | Evidence needed / status |
|---|---|---|
| Recording fidelity | Expected supported events correctly captured and ordered divided by expected supported events in a controlled fixture | Approved fixture and event oracle; NOT RUN |
| Workflow validity | Generated workflows that pass the accepted schema/policy checks divided by generation attempts, reported alongside invalid-input rejection | Approved schema and positive/negative cases; NOT RUN |
| Verified execution success | Eligible completed runs whose independent outcome assertions pass divided by eligible runs; report exclusions and incomplete runs separately | Actual run and output evidence; NOT RUN |
| Failure-classification quality | Correct classifications by defined category, with false-positive/false-negative results | Labeled controlled failure set; NOT RUN |
| Repair safety/effectiveness | Correct eligible proposals and verified repaired outcomes, with abstention, unsafe proposal, and approval-bypass results separately reported | Predefined mutation corpus and safety checks; NOT RUN |
| Approval integrity | Unauthorized or unapproved changed-locator executions in the approved negative-test set | Proposed safety invariant: none in the test set; no execution evidence |
| Outcome-verification integrity | Incorrect/missing/stale outputs rejected in the approved negative-test set | Proposed safety invariant: no false verified success in test set; NOT RUN |
| Resource/operational quality | Run duration, resource bounds, cancellation/restart behavior, and concurrency under approved workload | Limits and methods not yet approved; NOT RUN |
| User productivity/value | Comparable manual and assisted task effort including setup, review, failures, and maintenance | Founder/user task, consent/authorization, baseline, and trials absent |
| Accessibility | Results against approved keyboard/accessibility criteria | Criteria and audit not completed |

Do not infer a project target from Handbook stretch metrics, calculator outputs, proposed weights, or isolated environment smoke checks.

## 32. Product acceptance criteria

These are high-level review conditions for a future approved product baseline, not executed tests:

1. Every P0 capability in the ultimately approved scope has a traceable, source-qualified product/functional requirement and an observable acceptance approach.
2. Workflow recording, generation, management, execution, monitoring, failure handling, proposal review, outcome validation, versioning, and permissions have explicit boundaries.
3. The system never treats an attempted action or download as verified task success without the independent expected-result check.
4. Changed behavior cannot execute without a current, genuine, proposal-specific approval and still cannot exceed authorization.
5. Invalid, unsupported, ambiguous, stale, unauthorized, interrupted, and incorrect-result scenarios have defined safe outcomes.
6. Sensitive-data handling and evidence sanitization are explicit across the lifecycle.
7. Core operation does not require optional AI, if retained in the approved source requirements.
8. P0/P1/P2 classifications, exclusions, and any release scope are approved and reconcile with source conflicts before an MVP freeze.
9. Product value, usability, feasibility, safety, and performance claims have appropriate actual evidence before being represented as outcomes.

Each criterion requires a detailed SRS/acceptance method and actual evidence. None has passed through PRD preparation.

## 33. Assumptions

The following remain hypotheses or unknowns, not facts:

- A founder or target user has a recurring browser problem worth solving.
- Users trust and understand controlled repair proposals.
- Supported actions can be recorded, generated, and replayed reliably.
- Failure categories and eligible alternatives can be identified safely.
- Independent outcome assertions can meaningfully detect incorrect results.
- The proposed local-first scope and supported browser environment are feasible.
- Current candidate mandatory scope fits owner capacity and relevant constraints.
- Optional AI, scheduling, analytics, notifications, templates, or portability provide incremental value.
- One active run and local persistence are adequate for a validated initial need.
- Competition participation is applicable and aligns with the product scope.

See the [assumptions register](../phase-001-understand/ASSUMPTIONS_REGISTER.md) and Part B Section 9. Do not create duplicate canonical assumption IDs from this PRD.

## 34. Dependencies

Status below follows the current [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md) at task inspection. This PRD closes, waives, or reclassifies none.

| Dependency | Current status | Product-planning relevance |
|---|---|---|
| DEP-001 | RESOLVED — Handbook source identity/authority confirmed | Use confirmed source; individual requirement/conflict disposition remains separate |
| DEP-002 | OPEN | Formal Phase 000 acceptance and progression gate unresolved |
| DEP-003 | OPEN; candidate source baseline prepared | Exact competition edition/rules and deliverables unverified |
| DEP-004 | IN_PROGRESS | Candidate Python 3.14.7; persistent environment/compatibility incomplete |
| DEP-005 | PARTIALLY_VERIFIED | Git/repository observations have limits; identity/settings and reconciliation open |
| DEP-006 | OWNER_VERIFICATION_REQUIRED | Actual ChatGPT Project/source settings not evidenced |
| DEP-007 | BLOCKED | Live GitHub Projects access/configuration unavailable |
| DEP-008 | OPEN | MANORAX remains provisional; clearance incomplete |
| DEP-009 | OWNER_APPROVED — scoped | MIT intent applies to original owner-authored software; third-party rights/publication separate |
| DEP-010 | OPEN | Artwork rights/distribution and accessibility contrast remediation open |
| DEP-011 | PARTIALLY_VERIFIED | Source hierarchy/content integration not fully reconciled |
| DEP-012 | OPEN | Historical evidence/model/provenance gaps remain |
| DEP-013 | OWNER-APPROVED administrative crosswalk | MNR-001–030 parent labels and topic-level subdivision mapping approved within limits; historical conflicts remain |
| DEP-014 | OPEN — founder input pending | Genuine founder problem/workflow not established |

Re-check the canonical register before any later baseline or task handover; this table is a snapshot, not a status authority.

## 35. Product constraints

- The project name remains provisional; do not make legal/market-clearance claims.
- The current authorization covers conditional planning only; mandatory phase gates remain in force.
- Do not silently reinterpret approved requirements or the external Handbook; preserve source conflicts and source identifiers.
- Treat source-derived FR/NFR and all Part B capability priorities as proposed pending explicit review/approval.
- Keep any proposed technology stack, conceptual module, platform support, and execution contract unapproved until applicable validation/design gates.
- Preserve permission, privacy, safety, human-control, and actual outcome-verification boundaries in any future design.
- Keep estimates, dates, workload, performance targets, and budget unset where evidence is absent.
- Follow applicable official competition rules only after DEP-003 verification.
- Preserve owner MIT intent only within its approved original-contribution scope; do not infer third-party rights or publication approval.

## 36. Product risks and mitigation directions

These are product-level summaries; use the existing [master risk register](../master/RISK_REGISTER.md), technical risk register, and Section 9 rather than creating duplicate risk IDs.

| Risk | Potential consequence | Mitigation direction |
|---|---|---|
| Founder problem remains unknown | Product may solve no important user problem | Obtain genuine problem evidence through authorized, appropriate process |
| No manual baseline or participant findings | Value and user-fit claims remain unsupported | Keep claims hypothetical; validate before prioritization |
| Scope inventory conflict and missing requirement coverage | Missing/duplicated scope or false traceability | Reconcile row-by-row and preserve both requirement schemes |
| Technical feasibility inconclusive | Proposed workflow may not be deliverable | Do not claim feasibility; satisfy gates and run approved experiments later |
| Unsafe repair or permission bypass | Unintended external side effects | Define eligibility/approval rules, fail closed, and require security-negative evidence |
| False successful outcome | User may rely on an incorrect task result | Independent assertion and negative artifact verification |
| Sensitive information captured or exposed | Privacy/security harm | Minimize, filter, protect, and sanitize through the lifecycle |
| Unsupported performance/competition claims | Misleading product/release claims | Require actual measurement and official rules/source evidence |
| Scope exceeds solo capacity | Unfinished or unvalidated release | Reassess scope and capacity before freeze; avoid unsupported schedules |
| Provisional name/artwork/license uncertainty | Publication or rights risk | Retain scoped decisions and resolve applicable checks before distribution |

## 37. Competition alignment

The Handbook and owner-supplied material describe five weighted judging categories: Lifecycle Coverage and Depth (30), Codex Capability Use and Fit (25), Model and Reasoning-Effort Discipline (20), Working Result and Engineering Craft (15), and Problem Worth Solving and Originality (10). The Handbook verification record says competition details derive from prior owner text; DEP-003 records that the exact event/edition and official rulebook are not verified.

This PRD may support lifecycle traceability and problem definition, but it makes no eligibility, compliance, score, originality, or deadline claim. Do not treat the weights or categories as official applicable requirements until verified against the actual event rules.

## 38. Development lifecycle alignment

This PRD is a Phase 002 planning artifact. Its proposed product outcomes may inform later work only after source reconciliation and owner review.

| Lifecycle phase | Relationship to this PRD |
|---|---|
| 000 Setup & Initialization | Formal acceptance remains blocked/open |
| 001 Understand | Phase remains PLANNED/NO-GO; problem/research/feasibility gaps remain |
| 002 Plan | Conditional planning only; this PRD is a draft, not phase acceptance |
| 003 Design | Not started/authorized by this PRD; design requires its entry gate |
| 004 Build | No production implementation authorized here |
| 005 Test | No application tests run by this PRD task |
| 006 Review | Future review of actual implementation/evidence |
| 007 Deploy | No deployment/release authorized |
| 008 Automate | Future lifecycle stage; no autonomous process authorization |
| 009 Final Submission | Future; applicable competition rules remain unverified |

Use the [handover protocol](../master/PHASE_HANDOVER_PROTOCOL.md) and current entry records. This document does not modify phase status.

## 39. Requirements traceability

| Product concern | Candidate source/reference | State/next reconciliation |
|---|---|---|
| Product identity/problem | ADR-0001; project charter; founder problem record | Name provisional; problem unestablished |
| Candidate core capabilities | P0-01–P0-12 in Part B Section 5 | Proposed labels; reconcile 23-row and 45-row inventories |
| Optional/future capabilities | P1-01–P1-06 and P2-01–P2-05 in Sections 6–7 | Proposed; no implementation authority |
| Functional behavior | Handbook FR-01–FR-12 and owner FR-001–FR-012 | Distinct namespaces; semantic crosswalk unresolved |
| Quality/security | Handbook NFR-01–NFR-07 and HRC records | Proposed; target methods/values and approval pending |
| User interaction | Section 8 stories/use cases | Candidate only; Section 2 preservation check pending |
| Scope conflicts | Section 9; canonical HRC-001–HRC-017 | Open; preserve sources and owner decisions |
| Acceptance/evidence | Existing test, safety, and evidence registers | Plans exist; product tests not run and safety 0/70 |

The repository’s `BASE-*` identifiers are interim administrative labels, not original Handbook or MNR identifiers. Do not create a one-to-one ID crosswalk by number. Full traceability is a separate planned deliverable and remains incomplete.

## 40. Open product decisions

1. Which user problem and target workflow are real and sufficiently important? DEP-014 remains open.
2. Which source requirements are adopted as project baseline, and how are the two FR namespaces reconciled?
3. How are workflow listing, editing, archival, versioning, and basic import covered and bounded?
4. Is structured data extraction in product scope, and how is it distinct from downloaded-output verification?
5. Which supported browser/version, origins, actions, and environment constraints are justified and feasible?
6. What outcome assertions are supported, and what constitutes an authoritative expected result?
7. Which failures are eligible for repair; how are ambiguity, ranking, approval binding, expiry, and revocation handled?
8. What run/resource/retry/concurrency limits are justified by evidence?
9. How are the 23-item and 45-row MVP candidate sets reconciled and explicitly approved?
10. Which competition edition/rules, if any, apply?
11. Which user experience, accessibility, installation, and release conditions are required?
12. What evidence and owner capacity support schedule, effort, and success thresholds?

These are unresolved questions, not decisions made by this PRD.

## 41. Review and approval process

Current state: **DRAFT PREPARED — OWNER REVIEW PENDING.** Owner review should identify the exact document version reviewed, requested changes, accepted product statements, unresolved items, and explicit decision status.

Possible dispositions must remain distinct:

- Draft prepared.
- Documentation validation performed.
- Conditionally accepted for continued planning with named unresolved issues.
- Approved product/requirements baseline, only after applicable sources, conflicts, and gates are satisfied and the owner explicitly approves the exact version.

This task has not obtained owner approval. Review of this PRD alone cannot satisfy Phase 001 closure or formal Phase 002 entry.

## 42. Change-control process

Proposed procedure, subject to existing governance and owner approval:

1. Identify the affected statement, source, and current version.
2. Classify the change as correction, clarification, evidence update, source conflict, or scope/requirement change.
3. Explain impacts on product objectives, users, FR/NFR, P0/P1/P2, risks, security/privacy, dependencies, measures, and downstream artifacts.
4. Preserve both sources and open HRCs where conflict remains; do not silently overwrite an approved source.
5. Obtain the applicable owner/authority decision before treating a proposed change as approved.
6. Update version history, traceability, and affected canonical documents only with actual approval and evidence.
7. Revalidate links and status; keep implementation/test evidence separate from document approval.

The proposed source hierarchy in the master source register remains pending owner confirmation; this PRD does not establish a new precedence rule.

## 43. References and evidence

### Primary source/authority records

- [Master Source Register](../master/MASTER_SOURCE_REGISTER.md) — provenance and proposed hierarchy.
- [Handbook V3.0 Verification](../phase-001-understand/HANDBOOK_VERIFICATION.md) — owner-confirmed source identity, hash, extraction review, and visual-inspection limitation.
- [Owner Decision Confirmation](../../evidence/000-setup/OWNER_DECISION_CONFIRMATION_2026-12-14.md) — scoped decisions on Handbook, MNR labels, Python candidate, MIT intent, and provisional name.
- [MNR Backlog Register](../master/MNR_BACKLOG_REGISTER.md) — owner-approved parent MNR-001–MNR-030 labels and topic-level administrative crosswalk limits.

### Requirements, scope, and evidence records

- [Requirements Register](../phase-001-understand/REQUIREMENTS_REGISTER.md).
- [Requirements Conflict Register](../phase-001-understand/REQUIREMENTS_CONFLICT_REGISTER.md).
- [Dependency Register](../phase-001-understand/DEPENDENCY_REGISTER.md).
- [Phase 002 Entry Criteria](../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md).
- [Phase 002 Input Register](../phase-001-understand/PHASE_002_INPUT_REGISTER.md).
- [Part B Section 1 — Product Foundation](PART_B_SECTION_01_PRODUCT_FOUNDATION.md).
- [Part B Section 3 — Functional Requirements](PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md).
- [Part B Section 4 — Nonfunctional Requirements](PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md).
- [Part B Section 5 — P0 Scope](PART_B_SECTION_05_P0_MVP_SCOPE.md).
- [Part B Section 6 — P1 Scope](PART_B_SECTION_06_P1_OPTIONAL_SCOPE.md).
- [Part B Section 7 — P2 Scope](PART_B_SECTION_07_P2_FUTURE_SCOPE_AND_EXCLUSIONS.md).
- [Part B Section 8 — Stories and Use Cases](PART_B_SECTION_08_USER_STORIES_AND_USE_CASES.md).
- [Part B Section 9 — Constraints and Reconciliation](PART_B_SECTION_09_CONSTRAINTS_ASSUMPTIONS_AND_CONFLICTS.md).
- [MNR-004.01 task strategy](individual-tasks/MNR_004_01_PRD_TASK_PLAN.md).
- [Evidence and Codex usage policy](../master/CODEX_EVIDENCE_POLICY.md).

The external PDF itself was not reopened during this PRD drafting activity. The cited repository verification record documents its owner-confirmed identity, hash, 21-page text review, and limits; no visual rendering is claimed. No private user data or external PDF was copied into this repository.

## 44. SRS handover

MNR-004.02 may use this PRD only after owner review and with its actual approval status preserved. The SRS task should:

- Translate approved product outcomes into clear, testable software requirements without inventing architecture.
- Preserve Handbook FR-01–FR-12/NFR-01–NFR-07 separately from owner FR-001–FR-012 and resolve mappings through explicit review.
- Cover workflow editing/management, archive/import, structured extraction, supported actions/assertions, repair eligibility, approvals, run bounds, security, privacy, accessibility, and actual outcome verification.
- Link each requirement to an approved source, user/product need, proposed acceptance method, dependency/conflict, and later evidence status.
- Carry all open DEP/HRC and Phase 000/001 gates forward.

This is a handover outline only. MNR-004.02 is not started or authorized by this document; do not execute it automatically.

## Revision history

| Version | Date | Change | Approval |
|---|---|---|---|
| 0.1.0-draft | 2026-12-15 | Initial conditional PRD draft prepared from current repository records and owner-supplied planning material | Pending owner review |
