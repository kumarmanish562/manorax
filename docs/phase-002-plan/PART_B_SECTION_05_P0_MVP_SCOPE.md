# MANORAX Phase 002 — Plan
## Part B — Product Requirements and MVP Scope
### Section 5 — P0 Mandatory MVP Capabilities and Core Scope

**Source:** Owner-supplied Phase 002 P0 proposal and current repository source/requirement registers
**Associated work unit:** MNR-004
**Proposed organizational task:** MNR-004.06 — MVP scope preparation
**Intended canonical artifact:** `MVP_SCOPE.md` (this section is planning input, not the final artifact)
**Status:** Conditional planning draft; scope NOT FROZEN
**As-of date:** 2026-12-15

> Formal Phase 002 entry remains NOT MET / NO-GO. This section preserves the owner-supplied twelve-capability P0 proposal for review. It does not reconcile it completely with the separate 45-row repository inventory, approve requirements, freeze scope, validate product feasibility, or authorize implementation.

## 5.1 Proposed MVP definition

**Proposed MVP statement:** A local-first browser automation product that lets an authorized user record supported interactions, create and manage structured workflows, execute them deterministically, detect supported failures, discover eligible alternatives, propose bounded repairs for human review, verify actual outcomes, and preserve workflow history with controlled restoration.

This describes intended product behavior. The product is not implemented or validated. “Local-first,” deterministic core behavior, human approval, least privilege, sensitive-data protection, and outcome verification remain planning constraints to reconcile with the approved source requirements.

The MVP should demonstrate an integrated, bounded lifecycle rather than disconnected prototypes. It is not intended to automate every site or recover from every failure. Optional AI must not be required for mandatory deterministic behavior.

## 5.2 Source and scope authority

The supplied Phase 002 material lists twelve P0 capability candidates under P0-01–P0-12. These labels are proposed local tracking IDs, not Handbook identifiers. Preserve the twelve candidates during planning; do not silently remove or downgrade one. Their final scope and priorities remain subject to requirements/evidence reconciliation and explicit owner approval.

The Phase 001 repository contains a separate 45-row candidate inventory (20 P0, 10 P1, 15 future) with different IDs and granularity. The supplied Phase B scope has a 23-row list (12 P0, 6 P1, 5 P2). These inventories conflict and are not a frozen baseline. Reconcile row-by-row before finalizing `MVP_SCOPE.md`.

The Handbook-derived register reports an MVP direction that includes authorized single-tab/top-level-DOM recording, supported deterministic actions, a separate Playwright context, one active run, workflow CRUD/versioning, repair proposals, human approval, actual assertions, monitoring, and local installation; it also records exclusions such as cross-origin frames, shadow DOM, multi-tab automation, payment actions, credential capture, CAPTCHA bypass, and arbitrary scripts. Treat these as owner-confirmed source content but still proposed project requirements unless separately approved. Preserve any conflicts in HRC records.

## 5.3 Proposed P0 capability inventory

| Proposed ID | Mandatory capability candidate | Supplied FR relationship | Minimum planning direction |
|---|---|---|---|
| P0-01 | Browser action recording | FR-001 | Capture supported authorized actions; pause/stop and sensitive-data boundaries. |
| P0-02 | Structured workflow generation | FR-002 | Generate a validated structured workflow from supported input. |
| P0-03 | Workflow editing and management | FR-002, FR-009 (coverage unresolved) | Inspect/manage saved workflows, validate edits, preserve history; explicit FR coverage decision required. |
| P0-04 | Deterministic workflow execution | FR-003 | Execute valid supported steps under approved permissions and report actual state. Playwright remains proposed stack context, not an approved architecture decision. |
| P0-05 | Execution monitoring | FR-011 | Show truthful step/run status, failure, cancellation, approval, and verification state. |
| P0-06 | Failure detection | FR-004 | Classify only supported failures; distinguish non-locator failures. |
| P0-07 | Alternative selector discovery | FR-005 | Discover eligible alternatives only after supported failure; abstain when ambiguous. |
| P0-08 | Safe repair proposals | FR-006 | Present explainable, bounded proposals without execution or workflow mutation. |
| P0-09 | Outcome validation | FR-007 | Independently verify expected outcomes and reject incorrect/missing results. |
| P0-10 | Human approval | FR-008 | Require genuine, proposal-specific approval before changed-locator execution. |
| P0-11 | Version history and rollback | FR-009, FR-010 | Preserve prior definitions and support controlled restoration without rewriting history. |
| P0-12 | Security and permissions | FR-012; cross-cutting NFRs | Block unauthorized origins/actions and protect sensitive information throughout the lifecycle. |

The FR links above are provisional. Handbook FR-01–FR-12 and the supplied FR-001–FR-012 are distinct schemes. The crosswalk is unresolved. Editing/management is not fully covered by the supplied list, and Handbook FR-11 structured data extraction is a separate open coverage issue. No scope decision is made here about general data extraction, basic workflow import, or archival behavior.

## 5.4 Minimum boundaries for review

The following boundaries come from supplied product direction and the Handbook-derived register. They are candidates for explicit MVP scope and security review, not evidence of enforcement:

- Limit recording to supported interactions in an authorized browser context; exclude credentials and sensitive values from persisted workflows, logs, screenshots, and evidence.
- Execute only validated structured workflows and allowlisted supported operations; do not execute arbitrary scripts or unrestricted AI-generated browser instructions.
- Limit activity to explicitly authorized origins/actions; fail closed when permission context is missing, invalid, or revoked.
- Do not trigger selector repair for authentication, network, permission, or unrelated failures.
- Do not execute a changed locator or mutate the saved workflow before genuine approval bound to the proposal/context.
- Keep retries, run duration, concurrency, and resource use bounded after values and methods are approved.
- Treat ambiguity or unsupported states as abstention/failure; do not claim success without the required independent outcome check.
- Preserve immutable workflow history, actual approval decisions, and truthful run/result status.
- Keep optional scheduling, AI assistance, analytics, notifications, templates, and import/export enhancements outside mandatory scope unless the reconciled approved baseline says otherwise.
- Keep desktop/mobile automation, multi-user/cloud execution, and marketplace concepts outside this candidate MVP; verify against the two competing scope inventories.

The attachment and source registers contain unresolved boundaries around page/frame support, imports, extraction, archiving, download/artifact handling, exact supported actions, retry/time limits, and the target browser/runtime. Those must be decided through traceable requirements work.

## 5.5 Candidate P1/P2 distinction

The supplied 23-row proposal classifies scheduling, AI-assisted repair, analytics, notifications, workflow templates, and improved import/export as six P1 categories. It classifies desktop automation, mobile automation, multi-user collaboration, cloud execution fleets, and a workflow marketplace as five P2 categories. These classifications are retained as proposal context only; the separate 45-row inventory has different counts and granularity. Nothing is approved, deferred, or excluded by this table.

## 5.6 Capability dependencies and conceptual sequence

| Capability | Important prerequisite or relationship (proposed) |
|---|---|
| P0-01 Recording | Authorization and sensitive-data policy (P0-12), supported action definition. |
| P0-02 Workflow generation | Supported recording/input, validation rules, expected-outcome representation, permissions, versioning. |
| P0-03 Management | Valid workflow definitions, safe edit/validation behavior, immutable revision policy. |
| P0-04 Execution | Valid versioned workflow, runtime/environment evidence, permissions, bounds. |
| P0-05 Monitoring | Actual execution events and truthful outcome/approval states. |
| P0-06 Failure detection | Actual run/step result and an approved supported-failure taxonomy. |
| P0-07 Alternative discovery | Eligible failure classification, authorized page scope, ambiguity handling. |
| P0-08 Repair proposal | Candidate evidence, preserved outcome requirements, sanitized explanation. |
| P0-09 Outcome validation | Independent expected result/oracle, permitted artifact access, provenance/freshness conditions. |
| P0-10 Human approval | Specific proposal and current permissions; approval must not override prohibited operations. |
| P0-11 History/rollback | Valid definitions, approved changes, persistence integrity, authorization. |
| P0-12 Security/permissions | Cross-cutting enforcement across all capabilities. |

These relationships are not an approved technical architecture or fixed implementation order. Any sequencing proposal must be reconciled with feasibility evidence, dependencies, owner capacity, and phase gates; no effort or calendar estimate is established here.

## 5.7 Proposed integrated demonstration

The repository's W-01 report-download workflow is a **synthetic technical demonstration candidate**, not the founder's confirmed task. A future controlled demonstration might record a supported report workflow, generate and validate its structured form, review/edit it, execute normally, verify a fresh expected CSV, then use a controlled locator mutation to exercise failure classification, eligible alternative discovery, proposal review, genuine human approval, bounded retry, outcome verification, version history, and rollback.

Negative cases should include unauthorized origin/action, unsupported or ambiguous candidate, missing/stale approval, incorrect/missing/stale output, cancellation/interruption, permission revocation, and sensitive-value handling. This demonstration is a plan only; no fixture, application, execution, result, or safety conclusion is claimed.

## 5.8 Acceptance and evidence expectations

Eventual P0 acceptance requires actual evidence for all mandatory capabilities, not merely documentation. Evidence may include sanitized recording compared with an expected action sequence; validated generated workflow; valid and invalid edit/version records; actual execution transcript; truthful monitoring; controlled failure/classification results; candidate/ambiguity results; explained repair proposal; positive and negative output checks; genuine approval/rejection and bypass-prevention evidence; immutable history/rollback evidence; and security-negative results.

Integrated acceptance should verify a normal successful workflow, an eligible approved repair path, and unsafe/negative paths. The source proposes 20 integrated acceptance groupings; these are planning labels, not canonical tests or run results. Acceptance IDs, fixtures, expected outcomes, security coverage, and duplicate cases must be reconciled with the Section 3 FR draft, Section 4 NFR draft, and eventual canonical `ACCEPTANCE_CRITERIA.md`.

No capability maturity item is marked implemented, tested, or verified by this document. P0 entries are proposed scope only.

## 5.9 Scope change and freeze readiness

Any later add/remove/reclassification of a mandatory capability should record the exact prior and proposed scope, source/evidence, user and feasibility impact, security/safety impact, tests/acceptance impact, dependencies, schedule/capacity basis, owner decision, and version traceability. Existing decision and conflict registers should be reused. No scope change or freeze is approved here.

Before freezing scope, at minimum reconcile the 23-row versus 45-row inventories; preserve and resolve relevant FR/NFR source conflicts; decide workflow editing/management, structured extraction, import/archive boundaries; examine actual Phase 001 problem/feasibility/safety evidence; establish support environment and candidate acceptance; review risks, dependencies, and realistic owner capacity; and record explicit owner approval. Current blockers make freeze-readiness NOT ESTABLISHED.

## 5.10 Section assessment

| Area | Status |
|---|---|
| Twelve supplied P0 capability candidates | Preserved for review; not frozen |
| P0-to-FR/NFR traceability | Proposed; source IDs remain unreconciled |
| P0 boundaries and security constraints | Drafted; not implemented or tested |
| P1/P2 classification | Supplied proposal retained; 23/45 inventories conflict |
| W-01 demonstration | Synthetic candidate only |
| Integrated acceptance and evidence | Planned; not executed |
| Workflow management coverage | Open |
| Structured data extraction/import/archive coverage | Open |
| Formal MVP freeze | NOT AUTHORIZED |
| Formal Phase 002 entry | NOT MET / NO-GO |

**Part B, Section 5 status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** No production implementation, product validation, dependency closure, requirement approval, scope freeze, or formal phase progression is claimed.
