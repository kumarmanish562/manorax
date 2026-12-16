# MANORAX — User Stories and Acceptance Conditions

## Document control

| Field | Value |
|---|---|
| Document ID | `MANORAX-USS-001` — proposed document label |
| Version | 0.1.0-draft |
| Status | DRAFT — CONDITIONAL PLANNING; owner review pending |
| Phase / task | Phase 002 / MNR-004.05 (owner-supplied administrative mapping) |
| Owner | Manish |
| Prepared | 2026-12-16 (Asia/Calcutta) |
| Approval | Not approved; not a requirements baseline or MVP freeze |

> Formal Phase 002 entry remains NOT MET / NO-GO. These stories express proposed user value and system constraints. None is approved, implemented, or tested by being listed here.

## 1. Purpose, scope, and evidence rules

This document provides a review inventory of proposed user stories, epics, acceptance conditions, and traceability links for MNR-004.05. Its purpose is to support user-centered requirements review and MNR-004.06 scope analysis. It does not create GitHub issues, estimate effort, approve the MVP, or authorize implementation.

Evidence classification:

- **HYPOTHESIS:** user need, value, or persona awaiting validation.
- **SOURCE-DRAFT:** behavior derived from a repository planning draft, not an approved requirement.
- **OWNER-BRIEF:** candidate supplied in the current MNR-004.05 brief.
- **SYNTHETIC:** controlled demo scenario such as W-01; not a real personal workflow.
- **NOT RUN / NOT VERIFIED:** no execution evidence exists.

## 2. Sources and status

| Source | Status |
|---|---|
| [PRD](PRD.md) | Conditional draft; problem, user group, and value hypotheses remain unvalidated. |
| [Functional requirements](PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md) | FR-001–FR-012 candidate namespace, not approved. Workflow management and structured extraction gaps remain open. |
| [Non-functional requirements](PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md) | Preserves NFR-01–NFR-07 as proposed; performance and other targets are not approved. |
| [Use cases](USE_CASES.md) | Companion conditional draft; use-case keys are document-local review labels. |
| [Previous Section 8](PART_B_SECTION_08_USER_STORIES_AND_USE_CASES.md) | Previous candidate inventory; meanings and identifiers are preserved as crosswalk inputs. |
| [User research findings](../phase-001-understand/USER_RESEARCH_FINDINGS.md) | No participant findings supplied. |
| [Personal workflow register](../phase-001-understand/PERSONAL_WORKFLOW_REGISTER.md) | No personal workflow confirmed; W-01 is synthetic only. |
| [Dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md) | Current source for inherited dependency status. |

The Handbook `FR-01–FR-12` and owner-supplied `FR-001–FR-012` are distinct namespaces. Links to the latter below are provisional and do not establish equivalence with Handbook requirements.

## 3. Identifier and priority convention

The current brief and previous Section 8 reuse `US-*` labels with different meanings. This merged review inventory uses `D-US-001`–`D-US-069` as **temporary document-local keys** only. Each row also cites the latest brief’s source ID. Previous Section 8 references are captured by semantic crosswalk; neither source’s ID is silently overwritten. These draft keys are not canonical backlog or requirement identifiers.

P0, P1, and P2 are inherited planning proposals, not approved scope. P0-oriented stories are not automatically separate mandatory implementation tasks. MNR-004.06 owns scope selection. The final story count may change after deduplication and owner review.

## 4. Story template and readiness rules

Adopted stories should use: **As a [user/actor], I want [capability], so that [value].** Each adopted story should identify source, evidence class, priority source, related use cases, applicable FR/NFR references, dependencies, observable acceptance conditions, and actual approval/implementation/validation state.

A story is not ready for implementation merely because it is written in this format. Split or clarify stories that are not independently understandable and testable. Security-sensitive stories require negative conditions. Where a shared acceptance condition applies, keep the relationship explicit rather than duplicating or inventing criteria. Estimates and story points belong to MNR-005.01.

## 5. Proposed epic inventory

| Temporary epic key | Epic | Candidate relationship |
|---|---|---|
| E-01 | Browser recording | FR-001 |
| E-02 | Workflow creation and management | FR-002; management gap remains |
| E-03 | Deterministic execution | FR-003 |
| E-04 | Execution monitoring | FR-011 |
| E-05 | Failure detection | FR-004 |
| E-06 | Alternative discovery and repair | FR-005, FR-006 |
| E-07 | Human approval | FR-008 |
| E-08 | Outcome verification | FR-007 |
| E-09 | Version history and rollback | FR-009, FR-010 |
| E-10 | Security and privacy | FR-012 and applicable NFRs |
| E-11 | Local-first software quality | Proposed NFR-01–NFR-07 relationships |
| E-12 | Optional enhancements | Candidate P1 scope |

Epic keys are administrative groupings for review, not live milestones or approved architecture.

## 6. Consolidated mandatory-capability story candidates

All statements are proposed. Acceptance links refer to the condition inventory in section 8. Source IDs are from the latest brief unless noted.

### E-01 — Browser recording

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-001 | Brief US-001 | As a user, I want to start an authorized recording so that I can demonstrate a repetitive browser task. | D-UC-002 | USC-AC001, USC-AC002 |
| D-US-002 | Brief US-002 | As a user, I want supported navigation captured so that the workflow can reproduce permitted destinations. | D-UC-003 | USC-AC003 |
| D-US-003 | Brief US-003 | As a user, I want supported interactions captured so that I do not recreate every step manually. | D-UC-004 | USC-AC003, USC-AC005 |
| D-US-004 | Brief US-004 | As a user, I want captured actions kept in order so that the workflow reflects my demonstration. | D-UC-004 | USC-AC003 |
| D-US-005 | Brief US-005 | As a user, I want to stop recording so that later unrelated activity is excluded. | D-UC-005 | USC-AC004 |

Pause/resume appears in the earlier Section 8 draft but not as a separate story in the latest inventory. Treat it as an acceptance/open-scope question under D-US-001/D-US-005 until FR-001 is reconciled.

### E-02 — Workflow creation and management

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-006 | Brief US-006 | As a user, I want a structured workflow generated from supported recorded actions so that I can reuse the task. | D-UC-006 | USC-AC006 |
| D-US-007 | Brief US-007 | As a user, I want to inspect generated steps so that I understand the proposed workflow. | D-UC-007 | USC-AC008 |
| D-US-008 | Brief US-008 | As a user, I want invalid workflow definitions rejected so that unsupported automation cannot proceed unnoticed. | D-UC-009, D-UC-028 | USC-AC007, USC-AC011, USC-AC030 |
| D-US-009 | Brief US-009 | As a user, I want to edit supported workflow fields so that I can adjust permitted behavior. | D-UC-008 | USC-AC008 |
| D-US-010 | Brief US-010 | As a user, I want modifications validated so that invalid changes are not saved as executable workflows. | D-UC-008, D-UC-009 | USC-AC009 |
| D-US-011 | Brief US-011 | As a user, I want valid workflows saved so that I can reuse them later. | D-UC-010 | USC-AC006, USC-AC026 |
| D-US-012 | Brief US-012 | As a user, I want to open saved workflows so that I can inspect or execute them. | D-UC-011 | USC-AC026 |

Editing/listing/archive coverage remains a requirement gap; these stories do not resolve whether management belongs in FR-002, FR-009, a new approved requirement, or a deferred scope.

### E-03 — Deterministic execution

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-013 | Brief US-013 | As a user, I want to execute a saved workflow so that supported browser tasks can be repeated. | D-UC-012 | USC-AC010 |
| D-US-014 | Brief US-014 | As a user, I want the intended workflow version executed so that I know which definition was used. | D-UC-012, D-UC-023 | USC-AC010, USC-AC026 |
| D-US-015 | Brief US-015 | As a user, I want execution inputs validated so that invalid parameters do not initiate unsafe behavior. | D-UC-012, D-UC-028 | USC-AC011, USC-AC021 |
| D-US-016 | Brief US-016 | As a user, I want supported steps executed in their required order so that behavior is predictable. | D-UC-012 | USC-AC010 |
| D-US-017 | Brief US-017 | As a user, I want unsupported or invalid execution requests rejected so that unsafe operations are prevented. | D-UC-028 | USC-AC011, USC-AC030 |
| D-US-018 | Brief US-018 | As a user, I want an explicit execution result so that I can understand whether the outcome was verified. | D-UC-023 | USC-AC022–024 |

### E-04 — Execution monitoring

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-019 | Brief US-019 | As a user, I want to see current execution state so that I understand progress. | D-UC-013 | USC-AC012 |
| D-US-020 | Brief US-020 | As a user, I want step-level results so that I can identify an unsuccessful operation. | D-UC-013 | USC-AC012, USC-AC013 |
| D-US-021 | Brief US-021 | As a user, I want available execution timing information so that I can understand observed duration. | D-UC-023 | Measurement remains TBD; no performance claim. |
| D-US-022 | Brief US-022 | As a user, I want repair and verification status visible so that I understand the complete run result. | D-UC-013, D-UC-023 | USC-AC016–024 |

### E-05 — Failure detection

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-023 | Brief US-023 | As a user, I want supported target failures detected so that I understand why execution stopped. | D-UC-014 | USC-AC013 |
| D-US-024 | Brief US-024 | As a user, I want failures categorized so that I can distinguish unsuccessful conditions. | D-UC-014 | USC-AC013, USC-AC021 |
| D-US-025 | Brief US-025 | As a user, I want repair eligibility evaluated so that unsupported failures are not repaired unsafely. | D-UC-015 | USC-AC014, USC-AC021 |
| D-US-026 | Brief US-026 | As a user, I want failure information associated with the affected step so that investigation is clearer. | D-UC-014, D-UC-023 | USC-AC012–013 |

### E-06 — Alternative discovery and repair

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-027 | Brief US-027 | As a user, I want relevant alternatives discovered after an eligible failure so that a supported target issue may be recoverable. | D-UC-016 | USC-AC014–015 |
| D-US-028 | Brief US-028 | As a user, I want ambiguous candidates identified so that MANORAX does not silently select a target. | D-UC-016 | USC-AC015 |
| D-US-029 | Brief US-029 | As a user, I want to inspect a proposed repair so that I understand the intended change. | D-UC-017 | USC-AC016 |
| D-US-030 | Brief US-030 | As a user, I want supporting explanations so that I can review a proposal. | D-UC-017 | USC-AC016 |
| D-US-031 | Brief US-031 | As a user, I want repair changes bounded so that unrelated workflow behavior remains protected. | D-UC-017, D-UC-020 | USC-AC016–021 |
| D-US-032 | Brief US-032 | As a user, I want an explicit result when no suitable candidate exists so that failure is not concealed. | D-UC-016 | USC-AC014 |

### E-07 — Human approval

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-033 | Brief US-033 | As a user, I want to approve changed-target repairs before execution so that I retain control. | D-UC-018, D-UC-020 | USC-AC017, USC-AC019 |
| D-US-034 | Brief US-034 | As a user, I want to reject a repair so that an unwanted change does not execute. | D-UC-019 | USC-AC018 |
| D-US-035 | Brief US-035 | As a user, I want protected actions blocked while approval is pending so that automation cannot proceed prematurely. | D-UC-017–019 | USC-AC017 |
| D-US-036 | Brief US-036 | As a user, I want stale approval rejected so that an old decision cannot authorize a changed proposal. | D-UC-018, D-UC-020 | USC-AC020 |
| D-US-037 | Brief US-037 | As a user, I want approval decisions recorded so that the authorized behavior is traceable. | D-UC-018–020 | USC-AC019–020 |

### E-08 — Outcome verification

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-038 | Brief US-038 | As a user, I want the actual workflow outcome checked so that intended task success can be evaluated. | D-UC-021 | USC-AC022–024 |
| D-US-039 | Brief US-039 | As a user, I want incorrect outputs rejected so that completed actions do not create false success. | D-UC-022 | USC-AC023 |
| D-US-040 | Brief US-040 | As a user, I want missing or stale artifacts detected so that unrelated files cannot validate the current run. | D-UC-022 | USC-AC024–025 |
| D-US-041 | Brief US-041 | As a user, I want unavailable verification reported so that uncertainty is not called success. | D-UC-022 | USC-AC024 |
| D-US-042 | Brief US-042 | As a user, I want to inspect verification results so that I understand the basis of the final disposition. | D-UC-022, D-UC-023 | USC-AC022–025 |

### E-09 — Version history and rollback

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-043 | Brief US-043 | As a user, I want earlier workflow definitions preserved so that accepted history is not lost. | D-UC-024 | USC-AC026–027 |
| D-US-044 | Brief US-044 | As a user, I want approved modifications stored under a version policy so that changes remain traceable. | D-UC-010, D-UC-024 | USC-AC026–027 |
| D-US-045 | Brief US-045 | As a user, I want to inspect previous versions so that I understand workflow history. | D-UC-024 | USC-AC026 |
| D-US-046 | Brief US-046 | As a user, I want to restore an earlier definition so that I can recover a previous configuration. | D-UC-025 | USC-AC027 |
| D-US-047 | Brief US-047 | As a user, I want restoration verified so that I know which definition was recovered. | D-UC-025 | USC-AC027 |

### E-10 — Security and privacy

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-048 | Brief US-048 | As a user, I want recording limited to authorized contexts so that unrelated browser information is protected. | D-UC-002, D-UC-026 | USC-AC002, USC-AC021 |
| D-US-049 | Brief US-049 | As a user, I want unauthorized runtime operations blocked so that workflows stay within approved boundaries. | D-UC-026 | USC-AC021 |
| D-US-050 | Brief US-050 | As a user, I want prohibited credential values excluded from recordings so that private access data is protected. | D-UC-027 | USC-AC005 |
| D-US-051 | Brief US-051 | As a user, I want unrestricted generated browser code rejected so that execution remains controlled. | D-UC-028 | USC-AC030 |
| D-US-052 | Brief US-052 | As a user, I want repair prevented from expanding permissions so that recovery cannot bypass security. | D-UC-020, D-UC-026 | USC-AC019, USC-AC021 |
| D-US-053 | Brief US-053 | As a user, I want sanitized diagnostics so that run monitoring does not expose prohibited private information. | D-UC-013, D-UC-023, D-UC-027 | USC-AC005 |

### E-11 — Local-first software quality

| Draft key | Source ID | User story | Related use case(s) | Proposed acceptance link |
|---|---|---|---|---|
| D-US-054 | Brief US-054 | As a user, I want core workflow operations without mandatory external AI so that core use remains locally controlled. | D-UC-001, D-UC-012, D-UC-029 | USC-AC028; NFR-01 remains proposed. |
| D-US-055 | Brief US-055 | As a user, I want workflow interactions to meet reviewed responsiveness expectations so that routine use is practical. | D-UC-006, D-UC-012, D-UC-013 | Approved target and measurement: TBD; not measured. |
| D-US-056 | Brief US-056 | As a user, I want clear, operable controls so that recording and approval decisions are understandable. | D-UC-002, D-UC-018, D-UC-019 | Keyboard/accessibility criteria pending NFR review. |
| D-US-057 | Brief US-057 | As a user, I want incomplete executions identified accurately so that interruptions are not mistaken for completion. | D-UC-030 | USC-AC029 |
| D-US-058 | Brief US-058 | As a user, I want documented supported setup so that I can run MANORAX in a verified environment. | D-UC-001 | Compatibility and portability remain unverified. |

### E-12 — Optional P1 stories

| Draft key | Source ID | Story | Boundary |
|---|---|---|---|
| D-US-059 | Brief US-059 | As a user, I want to schedule eligible workflows so that approved work can run at defined times. | P1 candidate; permission, overlap, and cancellation rules required. |
| D-US-060 | Brief US-060 | As a user, I want optional AI-assisted repair analysis so that I can review additional explanations. | P1 candidate; advisory only, independently validated and authorized. |
| D-US-061 | Brief US-061 | As a user, I want analytics based on actual run history so that I can understand measured workflow behavior. | P1 candidate; no invented metrics. |
| D-US-062 | Brief US-062 | As a user, I want selected notifications so that I can review run outcomes. | P1 candidate; delivery cannot approve or authorize. |
| D-US-063 | Brief US-063 | As a user, I want reusable workflow templates so that I can start from a supported definition. | P1 candidate; output independently validated. |
| D-US-064 | Brief US-064 | As a user, I want controlled import/export so that supported definitions can be transferred. | P1 candidate; untrusted input and Handbook FR-02 reconciliation required. |

### Future P2 stories

| Draft key | Source ID | Story | Boundary |
|---|---|---|---|
| D-US-065 | Brief US-065 | As a future user, I want supported desktop automation. | P2 concept; not current browser MVP. |
| D-US-066 | Brief US-066 | As a future user, I want supported mobile automation. | P2 concept; not current browser MVP. |
| D-US-067 | Brief US-067 | As a future team user, I want collaborative workflow management. | P2 concept; identity and isolation unresolved. |
| D-US-068 | Brief US-068 | As a future user, I want approved cloud execution. | P2 concept; hosting, privacy, and permission decisions required. |
| D-US-069 | Brief US-069 | As a future user, I want a trusted workflow marketplace. | P2 concept; distribution and package safety unresolved. |

## 7. Acceptance conditions

The following 30 high-level conditions consolidate the latest brief’s acceptance inventory. They are not a complete executable test suite, and every one remains **NOT RUN**. `USC-AC-*` labels are temporary references, not canonical test IDs.

| Temporary condition | Scenario | Expected behavior | Story relationship |
|---|---|---|---|
| USC-AC001 | Start authorized recording | Recording begins within approved scope. | D-US-001 |
| USC-AC002 | Start unauthorized recording | Recording is blocked. | D-US-001, D-US-048 |
| USC-AC003 | Capture supported actions | Required action information and order are captured. | D-US-002–004 |
| USC-AC004 | Stop recording | Subsequent activity is excluded. | D-US-005 |
| USC-AC005 | Prohibited credential encountered | Value is excluded from workflow data and ordinary diagnostics. | D-US-003, D-US-050, D-US-053 |
| USC-AC006 | Generate valid workflow | Valid structured definition is available for review. | D-US-006, D-US-011 |
| USC-AC007 | Generate from invalid input | Generation/validation rejects invalid definition. | D-US-008 |
| USC-AC008 | Edit supported fields | Permitted edit is presented and validated. | D-US-007, D-US-009 |
| USC-AC009 | Save invalid modification | Change is rejected; prior accepted definition remains. | D-US-010 |
| USC-AC010 | Execute valid workflow | Traceable supported run begins in order. | D-US-013–016 |
| USC-AC011 | Execute invalid workflow | Run is blocked before unsafe actions. | D-US-015, D-US-017 |
| USC-AC012 | Observe execution | Applicable step-level state is visible. | D-US-019, D-US-020 |
| USC-AC013 | Supported target failure | Failure is associated with the affected step and classified. | D-US-023, D-US-024, D-US-026 |
| USC-AC014 | No suitable candidate | Explicit no-candidate disposition; no repair action. | D-US-025, D-US-032 |
| USC-AC015 | Ambiguous alternatives | Ambiguity is surfaced; no silent selection. | D-US-027, D-US-028 |
| USC-AC016 | Review proposal | Exact change, context, evidence, and uncertainty are reviewable. | D-US-029–031 |
| USC-AC017 | Approval pending | Protected action remains blocked. | D-US-033, D-US-035 |
| USC-AC018 | Repair rejected | Proposed target does not execute. | D-US-034 |
| USC-AC019 | Valid approval granted | Only the current exact authorized change may proceed after revalidation. | D-US-033, D-US-037, D-US-052 |
| USC-AC020 | Proposal/context changed after approval | Prior approval is rejected. | D-US-036 |
| USC-AC021 | Permission unavailable or denied | Operation is blocked; repair cannot bypass denial. | D-US-015, D-US-049, D-US-052 |
| USC-AC022 | Correct current-run output | Eligible for verified success when all defined checks pass. | D-US-038, D-US-042 |
| USC-AC023 | Incorrect output | Verification fails; run is not successful. | D-US-039 |
| USC-AC024 | Output absent or verification unavailable | Unverified/non-success, never verified success. | D-US-040–041 |
| USC-AC025 | Stale artifact | Rejected as evidence for current execution. | D-US-040 |
| USC-AC026 | Inspect historical workflow | Selected historical definition is identifiable and unchanged. | D-US-043–045 |
| USC-AC027 | Restore earlier definition | Intended workflow restoration is reported; prior history remains intact. | D-US-046–047 |
| USC-AC028 | Optional AI unavailable | Core workflow remains available if NFR-01 is approved. | D-US-054 |
| USC-AC029 | Execution interrupted | Incomplete run is not reported as successful. | D-US-057 |
| USC-AC030 | Unrestricted executable content supplied | Definition is rejected. | D-US-008, D-US-017, D-US-051 |

Acceptance conditions require refinement against approved requirements in MNR-005.05. They are not product tests and do not imply implementation.

## 8. Security and privacy acceptance invariants

- A permission denial remains effective even after a repair proposal is approved.
- Approval is explicit, current, and limited to one proposal/context; stale or changed context invalidates it.
- No changed-target action occurs while approval is absent, pending, or rejected.
- Candidate discovery never executes the target.
- Workflow input is validated; unrestricted generated browser code is rejected.
- Credentials, session information, personal data, and prohibited sensitive values are not ordinary workflow/log/evidence content.
- Incorrect, missing, stale, or unavailable output does not become verified success.
- Cancellation/interruption does not silently replay uncertain external side effects.
- Rollback restores workflow definition only; it does not undo arbitrary external effects.

These are proposed review invariants derived from repository governance and draft requirements. They have not been implemented or tested.

## 9. Requirement and use-case traceability

| Requirement draft | Story coverage |
|---|---|
| FR-001 recording | D-US-001–005, D-US-050 |
| FR-002 workflow creation | D-US-006–012, D-US-051 |
| FR-003 execution | D-US-013–018, D-US-033, D-US-057 |
| FR-004 failure detection | D-US-023–026 |
| FR-005 alternative discovery | D-US-027–028, D-US-032 |
| FR-006 repair proposal | D-US-029–032 |
| FR-007 outcome verification | D-US-018, D-US-038–042 |
| FR-008 approval | D-US-033–037 |
| FR-009 versioning | D-US-011, D-US-014, D-US-043–045 |
| FR-010 rollback | D-US-046–047 |
| FR-011 monitoring | D-US-019–022, D-US-026, D-US-053, D-US-057 |
| FR-012 permissions | D-US-001, D-US-015, D-US-017, D-US-048–053 |

| Historical quality source | Story relationships (provisional) |
|---|---|
| NFR-01 | D-US-054; local-first core and optional AI independence candidate. |
| NFR-02 | D-US-017, D-US-055, D-US-057; execution bounds/reliability are not numerically approved. |
| NFR-03 | D-US-056; usability/accessibility review pending. |
| NFR-04 | D-US-058; compatibility/reproducibility unverified. |
| NFR-05 | D-US-048–053; security/privacy controls are proposed. |
| NFR-06 | D-US-021–022, D-US-037, D-US-043–047, D-US-053; traceability/integrity proposals. |
| NFR-07 | D-US-008, D-US-055–058; maintainability/testability proposals. |

These are candidate many-to-many links, not the complete MNR-005.04 traceability matrix. Handbook FR-01–FR-12 remain separate; no source equivalence is asserted.

### Prior Section 8 story crosswalk (semantic, not one-to-one)

| Existing Section 8 candidate | Consolidated draft coverage |
|---|---|
| US-001–002 | D-US-001–006 |
| US-003, US-018 | D-US-007–012 |
| US-004 | D-US-013–018 |
| US-005, US-021 | D-US-019–022, D-US-053 |
| US-006 | D-US-023–026 |
| US-007, US-022 | D-US-027–028, D-US-032 |
| US-008 | D-US-029–032 |
| US-009, US-023 | D-US-033–037 |
| US-010, US-017, US-024 | D-US-038–042 |
| US-011–012 | D-US-043–047 |
| US-013 | D-US-048–052 |
| US-014 pause/resume | Acceptance/open-scope detail under D-US-001/005; behavior not independently adopted. |
| US-015–016 | D-US-008, D-US-050–051 |
| US-019 cancellation | D-US-057 / D-UC-030; exact cancellation semantics open. |
| US-020 execution limits | D-US-017, D-US-055, D-US-058; numeric limits TBD. |
| US-025 interruption | D-US-057 |
| US-026 AI independence | D-US-054 |
| US-027 keyboard access | D-US-056 |

The previous Section 8 IDs remain source references only. The crosswalk does not approve either inventory’s priorities or requirement meanings.

## 10. Open decisions and scope boundaries

1. Select primary persona only after owner review and relevant user evidence.
2. Reconcile the two prior inventories and approve a canonical future ID convention.
3. Resolve workflow listing/edit/archive coverage and Handbook FR-11 structured extraction separately.
4. Define supported action/input categories, sensitive-data policy, permissions, and origin boundaries.
5. Define cancellation, timeouts, retries, concurrency, interruption, restart, and idempotency rules.
6. Define repair eligibility, ambiguity, approval staleness/revocation, and repair persistence.
7. Define verification oracle, current-run artifact provenance, and unavailable-verification behavior.
8. Approve or defer P0/P1/P2 candidates during MNR-004.06; no freeze is made here.
9. Resolve applicable DEP/HRC issues through their existing records; do not add duplicate decision systems.

## 11. Dependencies, review, and MNR-004.06 handover

Use the current [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md) as authority and preserve all DEP-001–DEP-014 states, BLK-01–BLK-13, applicable HRC entries, and the Phase 002 NO-GO entry decision. Do not copy stale dependency status tables from earlier prompts.

MNR-004.06 inputs: 30 candidate use cases; 69 candidate stories (58 P0-oriented, 6 P1, 5 P2); 30 proposed acceptance conditions; 16 unrun E2E scenarios; all IDs provisional; primary persona unvalidated; workflow management and extraction gaps open; no implementation or testing evidence; PRD/FR/NFR approval pending; SRS absent; W-01 synthetic only. MNR-004.06 must select the smallest approved scope while preserving approved safety and correctness requirements.

**Approval:** pending. **Tests:** not run. **Implementation:** not performed. **Formal phase handover:** not issued.
