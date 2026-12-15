# MANORAX Phase 002 — Plan
## Part B — Product Requirements and MVP Scope
### Section 3 — Functional Requirements Specification (FR-001–FR-012)

**Source scheme:** Owner-supplied Phase 002 functional requirement list
**Status:** Draft candidate specification; not an approved baseline
**Authorization:** Conditional Phase 002 planning only
**As-of date:** 2026-12-14

> Formal Phase 002 entry remains NOT MET / NO-GO. Preserve the supplied FR-001–FR-012 labels. They are a distinct scheme from Handbook FR-01–FR-12, whose descriptions and IDs remain preserved in the [requirements register](../phase-001-understand/REQUIREMENTS_REGISTER.md). The semantic crosswalk below is provisional analysis. Nothing here is implemented, tested, or owner-approved as a final requirement.

## 3.1 Purpose and specification conventions

This section refines the twelve owner-supplied functional requirement summaries into candidate, observable software behaviors for later requirements review. The repository records that the owner confirmed the exact Handbook V3.0 PDF complete and authoritative on 2026-12-14; use the repository-derived register for now and retain its inspection limitations. This is not the final SRS. “Shall” appears only inside explicitly marked **candidate requirement text**; it does not create approval or implementation authority.

The acceptance conditions are proposed examples to refine during the acceptance-criteria work. All execution status remains `NOT_RUN`. Proposed priorities reflect the supplied P0/P1 direction only when noted; priority itself remains subject to reconciliation of the two candidate MVP inventories.

The expanded attachment also introduces subordinate labels such as `FR-001.01` and acceptance labels such as `AC-FR001-01`. These are new administrative proposals, not owner-approved canonical identifiers or Handbook IDs. Do not use them as stable traceability keys until their naming, exact clauses, counts, and cross-document use are reviewed. The attachment reports 114 proposed acceptance scenarios in one place and 113 in another; this draft adopts neither count.

## 3.2 Functional requirement summary

| ID (preserved) | Candidate capability | Candidate scope | State |
|---|---|---|---|
| FR-001 | Record browser actions | Capture only supported actions in an authorized session; pause/resume/stop behavior and sensitive-value handling require detail. | Draft |
| FR-002 | Create workflows | Normalize captured events into a validated structured workflow; editing/management coverage is a known gap. | Draft; gap open |
| FR-003 | Execute workflows | Execute an approved, valid workflow deterministically and report actual step/run outcomes. | Draft |
| FR-004 | Detect failures | Identify supported failure conditions and distinguish them from unrelated authentication/network/application failures. | Draft |
| FR-005 | Discover alternatives | Search only for eligible alternatives after supported locator failure; abstain when ambiguous. | Draft |
| FR-006 | Propose repairs | Present an explainable, bounded repair proposal without applying it automatically. | Draft |
| FR-007 | Validate outcomes | Independently verify expected output/result; fail closed on missing, malformed, stale, or incorrect output. | Draft |
| FR-008 | Human approval | Require explicit, current approval before changed-locator execution. | Draft |
| FR-009 | Version workflows | Preserve prior workflow definitions and associate runs with the version used. | Draft |
| FR-010 | Rollback | Restore a selected prior workflow through a controlled, traceable change without mutating history. | Draft |
| FR-011 | Monitor execution | Expose step and terminal status with sanitized diagnostic/evidence references. | Draft |
| FR-012 | Enforce permissions | Block actions outside authorized origin/action/session boundaries. | Draft |

## 3.3 Candidate requirement statements and acceptance conditions

### FR-001 — Record browser actions

**Candidate statement:** The system shall capture only supported browser actions within an explicitly authorized recording session and selected browser scope, and shall provide defined start, pause, resume, and stop controls. Pausing or stopping shall prevent further event capture for that session. Sensitive values excluded by the approved capture policy shall not be persisted.

**Candidate acceptance conditions:**

- An authorized supported interaction is recorded in the expected sequence and representation.
- Interactions outside the authorized browser scope are not captured.
- After pause/stop is acknowledged, subsequent interactions do not enter the recording.
- A disallowed sensitive value is absent from persisted workflow data and ordinary diagnostics.
- Unsupported actions are rejected or explicitly represented as unsupported, not silently transformed.

**Open detail:** Exact supported action catalog, authorized-tab model, sensitive-field policy, pause boundary, and error behavior require reconciliation with Handbook requirements and later design. No recording implementation or privacy test is claimed.

### FR-002 — Create structured workflows

**Candidate statement:** The system shall transform supported recorded events or an otherwise authorized workflow input into a normalized structured workflow, validate that workflow against the approved requirements, and reject unsupported or invalid actions before execution.

**Candidate acceptance conditions:**

- A valid supported event sequence yields a workflow accepted by the agreed validator.
- Invalid schema, missing required values, or unsupported action types are rejected with actionable diagnostics.
- Normalization preserves event order and required action meaning.
- Validation does not execute browser actions or introduce unrestricted executable code.

**Coverage gap:** The supplied mandatory product proposal includes workflow editing and management, while this supplied FR list names creation only. FR-009 addresses versioning but does not fully state edit/list/archive/review behavior. The owner must decide whether FR-002/FR-009 should be expanded or a separately approved requirement added. Do not silently assume coverage.

**Proposed management clauses for owner review:** listing and inspecting saved workflows; editing permitted metadata/steps; validating changes before execution eligibility; saving approved edits without mutating prior versions; retaining the prior executable definition if an edit is invalid; and archiving without violating history requirements. These are candidate extensions, not part of the accepted source wording.

### FR-003 — Execute workflows

**Candidate statement:** The system shall execute only an approved, validated workflow using supported deterministic operations, report actual per-step and terminal outcomes, and honor defined cancellation and resource boundaries.

**Candidate acceptance conditions:**

- A valid workflow against a controlled fixture performs the expected supported actions in order.
- Invalid or unauthorized workflows are rejected before side effects.
- Step status reflects observed execution; terminal success is not reported until required result checks pass.
- Cancellation stops subsequent operations and reports a non-success terminal state.
- Repeated runs under the same controlled conditions follow the defined deterministic contract; acceptable variability must be specified before testing.

**Open detail:** Supported operation set, execution limits, isolation, cancellation behavior, and exact determinism measure require requirements reconciliation. This does not select an execution architecture.

### FR-004 — Detect supported failures

**Candidate statement:** The system shall identify and report execution failures that are within the explicitly supported failure taxonomy, with enough sanitized context to distinguish eligible locator failures from authentication, network, permission, application, timeout, and unsupported-operation failures.

**Candidate acceptance conditions:**

- Each defined controlled failure fixture is assigned its expected category and step context.
- Unknown or ambiguous failures are reported as unknown/unsupported rather than guessed.
- Authentication, permission, and network failures are not mislabeled as locator failures eligible for repair.
- Diagnostic output excludes secrets and unrelated personal data.

**Open detail:** Taxonomy, severity, evidence capture, and eligibility rules must be reconciled and reviewed; no classifier exists or has been evaluated here.

### FR-005 — Discover alternative selectors

**Candidate statement:** After a supported locator failure has been classified as eligible, the system shall identify candidate alternatives only within the authorized page and supported DOM scope, and shall return no candidate when evidence is insufficient or ambiguous.

**Candidate acceptance conditions:**

- A controlled locator mutation with a unique approved alternative produces a candidate with its evidence.
- No eligible failure, unauthorized origin, or unsupported page scope produces no repair candidate.
- Multiple indistinguishable candidates produce an ambiguous/abstain result rather than an arbitrary selection.
- Authentication/network/permission failures do not trigger selector discovery.

**Open detail:** Candidate scope, scoring, thresholds, and ranking remain unapproved design/requirements questions. Do not invent performance targets.

### FR-006 — Propose repairs

**Candidate statement:** The system shall present a repair proposal that identifies the affected workflow version and step, the failed locator, the proposed alternative, supporting evidence, uncertainty/limitations, and expected impact, without changing or executing the workflow before approval.

**Candidate acceptance conditions:**

- An eligible candidate appears in a reviewable proposal with sufficient comparison/context to make a decision.
- An ineligible or ambiguous candidate produces no executable proposal.
- Proposal creation alone does not mutate a saved workflow or perform the changed-locator action.
- Rejecting/dismissing a proposal leaves the current workflow version unchanged.

**Open detail:** Required explanation fields and evidence fingerprints need source reconciliation and design later. This statement does not prescribe a UI or data schema.

### FR-007 — Validate outcomes

**Candidate statement:** The system shall evaluate the actual task result against an independently defined expected outcome and shall report success only when the required outcome conditions are satisfied.

**Candidate acceptance conditions:**

- A valid fresh expected artifact/result satisfying the oracle is accepted.
- Missing, malformed, stale, incomplete, or incorrect output is rejected as unsuccessful.
- Action completion or file existence alone is not sufficient when content/state verification is required.
- The verification result identifies which conditions passed or failed without exposing sensitive data.

**Open detail:** Trusted oracle ownership, artifact provenance/freshness, comparison rules, and allowed output types must be specified. W-01 CSV is a synthetic candidate, not a verified product scenario or test result.

**Separate scope gap:** Handbook FR-11 describes structured data extraction from explicitly allowed pages, including field-schema and row-constraint validation. The owner-supplied FR-001–FR-012 scheme does not name general structured extraction. Verifying a downloaded CSV is not automatically equivalent to extracting rows from a permitted page. Decide whether this behavior is in scope and how it relates to FR-007 or another requirement; neither inclusion nor exclusion is approved here. General-purpose scraping and unauthorized/bulk extraction are not implicitly included.

### FR-008 — Obtain human approval

**Candidate statement:** The system shall require explicit human approval for a specific eligible repair before any changed-locator execution, and shall reject absent, stale, duplicate, revoked, or mismatched approval.

**Candidate acceptance conditions:**

- No changed-locator action executes before a positive approval is recorded.
- Approval applies only to the reviewed workflow/version, candidate, origin, and proposed action; a material change invalidates it.
- Rejection or dismissal prevents the proposed repair from running.
- Duplicate, stale, or mismatched approval cannot authorize execution.
- Ordinary deterministic execution that does not change the approved workflow follows its separately approved permission contract.

**Open detail:** Identity/authentication of the approver, approval persistence, expiration, revocation, and sensitive-operation classes require owner/security review. No approval subsystem is implemented.

### FR-009 — Version workflows

**Candidate statement:** The system shall preserve workflow revisions so that a saved change creates a distinguishable revision and prior revisions remain retrievable and unmodified; each run and repair proposal shall reference the workflow revision to which it applies.

**Candidate acceptance conditions:**

- Saving an approved workflow change preserves the earlier definition and produces the expected new revision reference.
- A run remains associated with the exact revision it executed, even if a later revision is created.
- A proposal for an obsolete revision is recognized as stale and cannot be applied without renewed review.
- History does not expose protected values excluded by the data policy.

**Open detail:** Revision identity, persistence, and retention rules require reconciliation and later design. This requirement does not fully resolve the broader workflow management gap.

### FR-010 — Roll back workflows

**Candidate statement:** The system shall allow an authorized user to select an available earlier workflow revision for restoration while preserving all existing revision records and recording the resulting change.

**Candidate acceptance conditions:**

- Selecting an earlier revision restores its effective workflow content as a new current revision or otherwise under the approved immutable-history rule.
- Existing revisions remain unchanged and remain identifiable.
- Unauthorized or unavailable revision requests are rejected without modifying the current workflow.
- Subsequent runs identify the restored/current revision actually used.

**Open detail:** The exact restore semantics (new revision versus active pointer) are not chosen here and belong in reconciled requirements and later design.

### FR-011 — Monitor execution

**Candidate statement:** The system shall present actual workflow run state, per-step progress/results, terminal status, and relevant sanitized diagnostics/evidence references, distinguishing success, failure, cancellation, timeout, and unknown states.

**Candidate acceptance conditions:**

- The displayed state corresponds to the observed execution record and updates through defined transitions.
- A completed action with failed outcome verification is not displayed as task success.
- Cancellation, timeout, and unsupported failure are distinguishable from success.
- Logs and visible diagnostics follow the approved sensitive-data policy.

**Open detail:** Retention, presentation, telemetry, and audit scope need requirements reconciliation. This does not specify an interface.

### FR-012 — Enforce permissions

**Candidate statement:** The system shall enforce approved origin, action, session, and operation permissions before browser side effects, and shall reject operations outside the authorized scope, including prohibited navigation, imports, and unsupported actions as applicable.

**Candidate acceptance conditions:**

- An authorized operation within the defined scope is permitted.
- An operation outside the allowed origin/action/session scope is blocked before its side effect.
- Missing, invalid, or revoked authorization fails closed.
- Repair approval does not grant broader origin or action permissions than those already authorized.
- Permission failures are reported accurately and do not invoke selector repair.

**Open detail:** Permission granularity, origin matching, navigation policy, import rules, and exception handling require owner/security review and later validation. No permission mechanism is implemented or verified here.

## 3.4 Cross-cutting requirement constraints

These constraints apply across the candidate FRs and must be reconciled with the Handbook and governing security requirements:

- Use validated structured workflows and supported operations; never execute unrestricted AI-generated browser code.
- Protect credentials, session information, and personal data from persisted workflow content, logs, screenshots, and evidence.
- Enforce authorization independently of repair discovery or optional AI recommendations.
- Do not execute changed-locator behavior before genuine approval bound to the specific proposal.
- Treat unsupported, uncertain, or ambiguous states as failure/abstention, not success.
- Verify actual outcomes; do not infer success from issuing a command or completing a click.
- Keep mandatory execution deterministic and independent of optional AI.

These statements carry repository engineering constraints into planning; they do not claim implemented controls or replace Handbook wording.

## 3.5 Functional relationships and behavioral dependencies

The following dependency relationships are proposed planning analysis, not an implementation order or architecture:

| Requirement | Candidate relationships | Reason to review |
|---|---|---|
| FR-001 | FR-012 | Recording must remain authorized and safe. |
| FR-002 | FR-001, FR-007, FR-009, FR-012 | Valid reusable workflows need supported input, outcome definition, versioning, and permission boundaries. |
| FR-003 | FR-002, FR-009, FR-012 | Execution needs a valid version-bound workflow and permission checks. |
| FR-004 | FR-003 | Failure classification depends on actual execution context. |
| FR-005 | FR-004, FR-012 | Alternative discovery follows eligible failure classification within authorized scope. |
| FR-006 | FR-005, FR-007 | Proposal uses candidate evidence and preserves outcome expectations. |
| FR-007 | FR-002, FR-003, FR-012 | Verification needs an expected outcome and actual permitted result. |
| FR-008 | FR-006, FR-012 | Approval authorizes only a specific eligible proposal and cannot widen permissions. |
| FR-009 | FR-002, FR-007, FR-008 | Workflow evolution depends on validated changes and applicable approval. |
| FR-010 | FR-009, FR-012 | Restoration uses retained versions and authorized operation. |
| FR-011 | FR-003, FR-004, FR-007, FR-008 | Monitoring reports the observed execution, verification, and approval lifecycle. |
| FR-012 | Cross-cutting | Permission enforcement applies to every operation. |

These relationships are not necessarily strict sequencing constraints. Detailed component boundaries belong to later authorized design work.

## 3.6 Provisional semantic crosswalk

The following relationships are **analysis leads only**. A relationship does not mean equivalence, approval, or renumbering. Review exact Handbook wording and HRC records before making a disposition.

| Owner-supplied ID | Potentially related Handbook IDs | Why this needs review |
|---|---|---|
| FR-001 record | FR-01 | Both concern recording, but exact authorized scope and controls must be compared. |
| FR-002 create workflows | FR-02, FR-03 | Handbook separates normalization/schema validation from workflow CRUD/versioning. |
| FR-003 execute workflows | FR-04 | Handbook execution includes start/observe/cancel behavior. |
| FR-004 detect failures | FR-04, FR-06 | Execution status and eligible locator diagnosis are distinct behaviors. |
| FR-005 discover alternatives | FR-06 | Compare eligibility, supported failure types, and candidate behavior. |
| FR-006 propose repairs | FR-07 | Compare explanation, fingerprints, and approval persistence requirements. |
| FR-007 validate outcomes | FR-05 | Compare explicit output assertions and failure semantics. |
| FR-008 human approval | FR-07 | Compare exact approval binding, stale/duplicate rejection, and side-effect boundary. |
| FR-009 version workflows | FR-03, FR-08 | Handbook covers workflow revisions and validated repair versioning. |
| FR-010 rollback | FR-08 | Compare rollback semantics and immutability. |
| FR-011 monitor execution | FR-04, FR-09 | Handbook separates execution state from logs/artifact diagnostics. |
| FR-012 permissions | FR-10 and NFR-05 | Compare origin/action/import restrictions and security obligations. |
| Structured data extraction gap | Handbook FR-11 | Decide whether extraction is distinct from outcome verification and whether it is in scope. |
| Optional scheduling/AI | Handbook FR-12 | Preserve as proposed optional/P1 direction; do not make mandatory core depend on AI. |

The canonical Handbook register remains authoritative for its source IDs. The owner-supplied IDs remain preserved. The owner's source-authority decision for Handbook V3.0 is recorded; DEP-001 is resolved for source identity/authority. No mapping is approved by this table; document exact overlap, conflict, gap, evidence, and proposed disposition in the canonical traceability/conflict records.

## 3.7 Coverage gaps and unresolved decisions

1. **Workflow editing/management:** Mandatory in the supplied MVP proposal, but not explicitly specified as a complete capability in FR-001–FR-012. Decide whether to expand FR-002/FR-009 or add a separately approved requirement.
2. **Requirement scheme conflict:** The 12 supplied IDs differ semantically from Handbook FR-01–FR-12; complete the semantic crosswalk before baseline approval.
3. **NFR/security cross-references:** Cross-cutting privacy, boundedness, auditability, accessibility, compatibility, and reproducibility requirements must link to the separate NFR scheme without inventing IDs.
4. **P0 classification:** Supplied FRs are associated with the proposed P0 list, but the 23-row and 45-row candidate inventories conflict; reconcile scope and priority.
5. **Acceptance detail:** The examples here need exact test fixtures/oracles, preconditions, thresholds where justified, and evidence references before adoption.
6. **Evidence and approval:** No requirement is marked reviewed/approved/implemented/verified solely from this draft.
7. **Handbook FR-11 data extraction:** Its allowed-page extraction and schema/row-validation behavior is not explicitly covered by the supplied twelve-item list; decide and trace it separately. Do not treat output verification as a complete substitute.
8. **Handbook FR-12 optional capabilities:** Scheduling and AI-assisted proposals remain proposed optional/P1 functionality; reconcile exact scope without weakening the deterministic-core constraint.

## 3.8 Requirement maturity and traceability fields

For eventual canonical SRS entries, retain at least: identifier and source scheme; exact source reference; title; candidate wording; rationale; proposed priority and its source; preconditions; expected behavior; failure behavior; constraints; dependencies; proposed acceptance; related story/use case/backlog items; evidence status; conflict references; and actual approval state. Avoid duplicating canonical FR definitions across documents; link to the approved source once the target artifact structure is confirmed.

Suggested maturity labels are administrative only and must align with repository conventions: `IDENTIFIED`, `DRAFT`, `CONFLICTED`, `REVIEWED`, `APPROVAL_PENDING`, `APPROVED`, `IMPLEMENTED`, `VERIFIED`, or `SUPERSEDED`. Do not use `APPROVED`, `IMPLEMENTED`, or `VERIFIED` without the required evidence and decision.

## 3.9 Section assessment

| Assessment | Status |
|---|---|
| Supplied FR-001–FR-012 identifiers preserved | Yes; kept separate from Handbook IDs |
| Candidate behavior and acceptance examples drafted | Yes; all are proposals |
| Semantic crosswalk | Initial analysis only; unresolved |
| Workflow editing/management gap | Explicitly open |
| Structured data extraction gap (Handbook FR-11) | Explicitly open; distinct from output verification |
| Proposed subordinate/acceptance identifiers | Not adopted; source attachment's proposed totals conflict (113/114) |
| Security/privacy constraints | Carried as requirements candidates; not tested |
| Formal requirement approval | Pending / not authorized |
| Implementation and verification | Not claimed; NOT_RUN |
| Formal Phase 002 entry | NOT MET / NO-GO |

**Part B, Section 3 status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** No functional tests, implementation, requirement approval, MVP freeze, or phase progression occurred through this draft.
