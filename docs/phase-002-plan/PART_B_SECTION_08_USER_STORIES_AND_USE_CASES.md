# MANORAX Phase 002 — Plan

## Part B — Product Requirements and MVP Scope

### Section 8 — User Stories and Use-Case Framework

**Source:** Owner-supplied Section 8 brief; current repository planning drafts and requirements register
**Associated work unit:** MNR-004
**Proposed organizational task:** MNR-004.05 — draft user stories and use cases
**Status:** Conditional planning draft; proposed identifiers and behaviors require reconciliation and approval
**As-of date:** 2026-12-15

> Formal Phase 002 entry remains NOT MET / NO-GO. This document translates proposed needs into planning candidates. It does not approve requirements, freeze P0 scope, authorize implementation, verify product behavior, close dependencies, or begin Phase 003.

## 8.1 Purpose and limits

User stories express a user need and intended value. Use cases describe an actor’s interaction with the system, including preconditions, normal and alternative paths, failures, and resulting state. They can inform later acceptance criteria and backlog work, but do not replace the requirements baseline or actual validation.

This draft captures the supplied story/use-case inventory in a repository-readable form and preserves material conflicts for review. It is not a canonical `USER_STORIES.md` or `USE_CASES.md` baseline. The supplied attachment says its initial 13 stories preserve Part B Section 2 meanings, but Section 2 is not yet in the repository, so that correspondence remains unverified.

## 8.2 Authority and identifier rules

- The supplied `US-*`, `UC-*`, `ACT-*`, and acceptance labels are candidate planning identifiers, not Handbook IDs or approved canonical keys.
- Preserve the owner-supplied `FR-001–FR-012` namespace separately from Handbook-derived `FR-01–FR-12`. Crosswalks below are analysis leads only.
- The Handbook-derived requirements register is a repository summary of the owner-confirmed Handbook copy. This task did not independently inspect the PDF or validate every proposed story against its page text.
- Use the current [functional requirements draft](PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md), [P0 scope draft](PART_B_SECTION_05_P0_MVP_SCOPE.md), and [requirements register](../phase-001-understand/REQUIREMENTS_REGISTER.md) as planning references, not as approved requirements.
- The attachment's 283 acceptance-entry total is unreconciled and must not be represented as a verified test count. Acceptance labels are not adopted as stable IDs here.
- No participant research, story review, product test, or software behavior verification occurred.

## 8.3 Actor candidates and system boundary

The roles below describe responsibilities in a proposed single-user local MVP. They do not imply multiple authenticated accounts, enterprise role-based access control, or a finalized permission model. The same authorized local user may perform several responsibilities, subject to actual system permissions.

| Candidate actor | Responsibility in a proposed scenario | Scope note |
|---|---|---|
| Local workspace owner | Controls local configuration and authorizes applicable operations | Human authority remains subject to permission boundaries |
| Workflow creator | Records a supported demonstration and creates a workflow | Recording must be explicitly initiated and bounded |
| Workflow editor/maintainer | Inspects, changes, versions, or restores a workflow | Editing and management coverage is an open requirement issue |
| Workflow executor | Starts or cancels an eligible run | Each run must revalidate workflow and permission context |
| Execution observer | Inspects truthful current or historical status | Observation does not grant execution authority |
| Repair reviewer | Reviews and decides on an eligible repair proposal | Approval applies only to a specific valid proposal/context |
| Outcome reviewer | Reviews observed results against defined expectations | A command or downloaded file alone does not prove success |
| Authorized target site/browser | Supplies the permitted browser interaction context | Not an authority for MANORAX permissions |
| Local file environment | Supplies permitted workflow or output artifacts | Untrusted input requires validation and sensitive-data controls |
| Optional AI, scheduler, notification service | May support separately approved optional behavior | Not required by the deterministic core; no integration authorized |

Desktop, mobile, collaboration, cloud-worker, and marketplace actors remain future P2 concepts from [Section 7](PART_B_SECTION_07_P2_FUTURE_SCOPE_AND_EXCLUSIONS.md). They are outside the proposed initial browser-MVP boundary.

## 8.4 Story convention and review fields

Suggested form: **As a [role], I want [capability], so that [benefit].** A reviewed story should record its source and status, priority source, applicable need/requirement references, dependencies, acceptance conditions, related use cases, evidence, and actual approval/implementation/verification states. Use `NOT_RUN`, `NOT_VERIFIED`, or `PENDING` where evidence does not exist.

INVEST (independent, negotiable, valuable, estimable, small, testable) may be used as a review aid. A story that is not independently estimable or testable should be split or retained as an open planning item; the acronym does not establish readiness.

## 8.5 Candidate P0 story inventory

The first 13 labels and statements reproduce the attachment's proposed primary inventory. The next 14 are additional proposed refinements. Priority is inherited from the supplied inventory and remains subject to scope reconciliation and explicit approval.

| Candidate ID | User need summary | Provisional requirement reference(s) |
|---|---|---|
| US-001 | Record supported browser actions for reuse | FR-001 |
| US-002 | Generate a structured reusable workflow | FR-002 |
| US-003 | Review and modify saved workflow definitions | FR-002, FR-009 |
| US-004 | Execute a supported workflow predictably | FR-003 |
| US-005 | Monitor execution progress and steps | FR-011 |
| US-006 | Understand supported failure classifications | FR-004 |
| US-007 | Discover eligible alternative selectors for review | FR-005 |
| US-008 | Understand a repair proposal before deciding | FR-006 |
| US-009 | Approve or reject an eligible repair | FR-008 |
| US-010 | Verify actual workflow outcomes | FR-007 |
| US-011 | Inspect retained workflow versions | FR-009 |
| US-012 | Restore an earlier workflow version | FR-010 |
| US-013 | Prevent operations outside authorized boundaries | FR-012 |
| US-014 | Pause and resume recording so only intended activity is captured | FR-001 |
| US-015 | Exclude sensitive information from persisted recordings | FR-001, FR-012 |
| US-016 | Reject invalid workflow definitions before execution | FR-002, FR-012 |
| US-017 | Define expected outcomes independently of action completion | FR-002, FR-007 |
| US-018 | List and inspect saved workflows | FR-002, FR-009; coverage gap |
| US-019 | Cancel an active run to stop further unintended actions | FR-003 |
| US-020 | Enforce execution limits | FR-003; NFR-02 |
| US-021 | Inspect sanitized historical run information | FR-011, FR-012 |
| US-022 | Identify ambiguous repair candidates without arbitrary selection | FR-005, FR-006 |
| US-023 | Reject stale or duplicate repair approvals | FR-008 |
| US-024 | Reject missing, malformed, stale, or incorrect outputs | FR-007 |
| US-025 | Represent interrupted runs truthfully | FR-003, FR-011 |
| US-026 | Use mandatory core behavior without external AI | FR-003; NFR-01 |
| US-027 | Use critical interactions with keyboard-accessible controls | NFR-03 |

The attachment maps these statements to the supplied FR namespace. That mapping is not proof of coverage: workflow CRUD/editing is not fully specified in the supplied FR set, and Handbook FR-11 structured extraction remains a separate unresolved gap. The story inventory does not settle these conflicts.

## 8.6 Candidate optional and future stories

These six P1 and five P2 candidates preserve the supplied categories. Their IDs are proposed labels and priority/scope still require review.

| Candidate ID | Priority | User need summary | Boundary |
|---|---|---|---|
| US-P101 | P1 | Schedule eligible recurring workflows | Optional; permission and concurrency rules required |
| US-P102 | P1 | Request advisory AI assistance for a repair explanation | Optional; sanitize inputs and validate outputs independently |
| US-P103 | P1 | Review analytics based on actual history | Optional; metrics must derive from real records |
| US-P104 | P1 | Receive selected notifications | Optional; delivery cannot approve or authorize operations |
| US-P105 | P1 | Start from a reusable workflow template | Optional; produce an independently validated draft |
| US-P106 | P1 | Improve controlled workflow import/export | Optional; reconcile with Handbook FR-02 and untrusted-input boundaries |
| US-P201 | P2 | Reuse supported desktop application workflows | Future platform and safety feasibility required |
| US-P202 | P2 | Reuse supported mobile workflows | Future device and permission feasibility required |
| US-P203 | P2 | Share workflows with authorized collaborators | Future identity, isolation, and audit decisions required |
| US-P204 | P2 | Dispatch an authorized isolated remote run | Future tenant, secret, network, and resource controls required |
| US-P205 | P2 | Discover or import controlled workflow packages | Future publisher, integrity, review, and package safety required |

## 8.7 Candidate core use-case inventory

Each use case requires a complete specification before implementation planning: identifier/status, actors, trigger, preconditions, permissions, main flow, supported alternatives, exception/cancellation/interruption flows, postconditions, security/privacy constraints, traceability, acceptance evidence, and unresolved limitations.

| Candidate ID | Scenario | Primary participant |
|---|---|---|
| UC-001 | Start authorized browser recording | Workflow creator |
| UC-002 | Pause, resume, and stop recording | Workflow creator |
| UC-003 | Generate and validate a structured workflow | Workflow creator/system |
| UC-004 | Inspect and edit a workflow | Workflow editor |
| UC-005 | Define expected workflow outcomes | Outcome reviewer |
| UC-006 | Execute a validated workflow | Workflow executor |
| UC-007 | Monitor an execution | Execution observer |
| UC-008 | Detect and classify a supported failure | System |
| UC-009 | Discover eligible alternative selectors | System |
| UC-010 | Review and decide on a repair proposal | Repair reviewer |
| UC-011 | Execute an approved bounded repair | System |
| UC-012 | Validate actual workflow outcomes | System/outcome reviewer |
| UC-013 | Preserve an accepted workflow version | Workflow maintainer |
| UC-014 | Restore an earlier workflow version | Workflow maintainer |
| UC-015 | Cancel an active execution | Workflow executor |
| UC-016 | Enforce authorization and reject prohibited operations | System |
| UC-017 | Inspect historical run and artifact information | Execution observer |
| UC-018 | Handle unexpected interruption and restart | System |
| UC-019 | Operate mandatory core without external AI | Workspace owner |
| UC-020 | Complete critical interactions with accessible controls | Authorized user |

Optional UC-P101–UC-P106 and future UC-P201–UC-P205 are proposed by the source attachment only. Keep them subordinate to approved P1/P2 scope; they are not expanded into build-ready scenarios here.

## 8.8 Cross-cutting scenario rules

For each applicable use case, later acceptance review should test both successful and negative behavior. At minimum, document and verify:

- Permission and origin/action boundaries are checked before each sensitive side effect; approval does not widen permission.
- Invalid or unsupported workflows, ambiguous alternatives, missing/stale/duplicate approvals, and revoked authorization fail closed.
- No changed-locator operation runs before genuine approval bound to the current proposal and context.
- Actual outcomes are checked against independent expectations; missing, stale, malformed, or incorrect outputs are not success.
- Cancellation and interruption stop or safely bound further actions; restart does not blindly replay a possibly completed external operation.
- History and diagnostics reflect actual events while excluding credentials, session information, and other sensitive values.
- The mandatory core remains deterministic and usable without an optional external AI service, if confirmed in the approved requirements.
- Critical interactions have observable keyboard operation, focus, labels, and status; exact accessibility criteria remain subject to NFR reconciliation.

These are proposed review conditions drawn from repository security and requirement summaries. They are not evidence of implemented controls or complete acceptance coverage.

## 8.9 Integrated scenario candidate

The supplied W-01 report-download flow can be retained only as a **synthetic fixture candidate**, not as the founder's confirmed workflow or evidence of user value. A later controlled scenario could cover authorized recording, generated-workflow validation, normal execution, independent verification of a fresh expected artifact, controlled failure, proposal review, explicit approval, bounded retry, truthful result/history, and rollback. Each stage requires a real fixture, approved requirements, and observable evidence before any success claim. No such execution occurred in this planning task.

## 8.10 Traceability and acceptance status

| Relationship | Draft status | Required reconciliation |
|---|---|---|
| Story → owner-supplied FR-001–FR-012 | Candidate links recorded above | Confirm semantic coverage and resolve omissions |
| Story → Handbook FR-01–FR-12 | Not crosswalked here | Compare exact source requirements and preserve HRC conflicts |
| Story → NFR-01–NFR-07 | Partial references only | Map each applicable quality/security constraint |
| Story → use case | Proposed coverage by scenario names | Review detailed flows and missing links |
| Acceptance references | Not adopted | Resolve duplicate/count discrepancy and define stable keys |
| Story → original Section 2 inventory | Not verified | Prepare Section 2 and compare IDs/statements |

The attachment's acceptance rows may guide future scenario drafting, but this document does not assert a total of 283 unique or valid cases. Deduplicate, source, and review acceptance conditions against the authoritative requirement set before adopting any count.

## 8.11 Open issues and prerequisites

1. Part B Section 2 is not yet prepared in the repository; verify the asserted preservation of US-001–US-013 against it.
2. Reconcile the candidate functional-requirement namespace with Handbook FR-01–FR-12, especially editing/management, basic workflow import, archival, and structured extraction.
3. Inspect any existing source-of-record story/use-case material before adopting candidate identifiers. No canonical `USER_STORIES.md` or `USE_CASES.md` file was present in the inspected planning-document inventory.
4. Reconcile the acceptance scenario count and labels; the supplied aggregate is not validated.
5. Validate actor boundaries, permission ownership, and approval semantics without implying enterprise roles in the single-user MVP.
6. Reconcile all story/use-case coverage with the competing P0 inventory, P1/P2 scope, NFRs, and dependency register.
7. Obtain actual founder workflow evidence and approved problem/feasibility/safety findings before treating W-01 as relevant product evidence.
8. Preserve all DEP-001–DEP-014 states; this section closes, waives, or defers none.

## 8.12 Source handling and limitations

The 1,926-line supplied text was reviewed as an owner-provided planning input. It contains rendered simulator/widget text, exported Mermaid styling, identifiers, acceptance references, and counts that require normalization. This draft retains useful inventories and safety boundaries while excluding renderer output and avoiding the claim that the attachment's “prepared” label means repository completion or owner approval.

The source attachment names repository revision `62234c5bf30e4a6903dfaa76dc8899dbe148c9a0` for its earlier register inspection. The current workspace revision at review was `f0d3d97eac459e2b571dd4d3343f008c803c0bf7`; this task independently inspected the current register and relevant Phase 002 drafts, not the original PDF or the claimed earlier session. No research, participant validation, application test, implementation, dependency closure, or phase handover occurred.

## 8.13 Status

**Section 8: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** The story and use-case inventories are candidate planning material, not an approved or complete requirements baseline. Section B.8 is not accepted as complete. Formal Phase 002 entry remains NOT MET; MVP freeze, implementation, and Phase 003 progression remain unauthorized.
