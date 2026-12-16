# MANORAX — Use Cases and User Interaction Scenarios

## Document control

| Field | Value |
|---|---|
| Document ID | `MANORAX-UCS-001` — proposed document label |
| Version | 0.1.0-draft |
| Status | DRAFT — CONDITIONAL PLANNING; owner review pending |
| Phase / task | Phase 002 / MNR-004.05 (owner-supplied administrative mapping) |
| Owner | Manish |
| Prepared | 2026-12-16 (Asia/Calcutta) |
| Approval | Not approved; not a requirements baseline or MVP freeze |

> Formal Phase 002 entry remains NOT MET / NO-GO. This document specifies proposed interactions. It does not establish validated personas, implemented behavior, passed tests, approved requirements, or phase progression.

## 1. Purpose and scope

This draft organizes candidate actors, personas, user needs, journeys, use cases, quality relationships, and end-to-end scenarios for the proposed local-first browser workflow product. It is an input to requirements review and MNR-004.06 scope analysis, not a build authorization.

The proposed scope covers authorized recording, structured workflow creation and management, supported execution, monitoring, failure classification, bounded repair proposals, human approval, actual outcome verification, version history, rollback, and permissions. Optional and future capabilities remain separate from the proposed core.

## 2. Sources, authority, and evidence status

| Source | Actual status and use |
|---|---|
| [PRD](PRD.md) | Version 0.1.0-draft; conditional, unapproved product hypotheses. |
| [Functional requirements draft](PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md) | FR-001–FR-012 are owner-supplied candidate labels; not approved. Workflow management and structured extraction gaps remain open. |
| [Non-functional requirements draft](PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md) | Historical NFR-01–NFR-07 preserved; proposed quality statements are not approved. |
| [Existing Section 8 draft](PART_B_SECTION_08_USER_STORIES_AND_USE_CASES.md) | Prior scenario inventory; candidate IDs and meanings retained as source references below. |
| [Target user analysis](../phase-001-understand/TARGET_USER_ANALYSIS.md), [persona frameworks](../phase-001-understand/USER_PERSONAS.md), [needs matrix](../phase-001-understand/USER_NEEDS_MATRIX.md) | Conditional hypotheses only; not participant-validated. |
| [Research findings](../phase-001-understand/USER_RESEARCH_FINDINGS.md) | No participant findings supplied. |
| [Personal workflow register](../phase-001-understand/PERSONAL_WORKFLOW_REGISTER.md) | No confirmed personal workflow; W-01 is synthetic only. |
| [Baseline measurement](../phase-001-understand/BASELINE_MEASUREMENT.md) | No actual manual trials or results. |
| [Dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md), [Phase 002 entry criteria](../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md) | Inherited blockers remain open; formal entry is NO-GO. |

The Handbook V3.0 copy is owner-confirmed as complete and authoritative; repository summaries retain the source-inspection limits and pending individual requirement review. Handbook FR-01–FR-12 and owner-supplied FR-001–FR-012 are different namespaces. No numeric equivalence is inferred. The repository source hierarchy remains proposed pending owner confirmation.

### Evidence labels

- **SOURCE-DRAFT:** derived from an inspected repository draft, itself not approved.
- **OWNER-BRIEF:** supplied as planning direction; not independently validated.
- **HYPOTHESIS:** intended user, need, or benefit without research validation.
- **SYNTHETIC:** controlled demonstration concept, not personal workflow evidence.
- **NOT RUN / NOT VERIFIED:** no execution or validation evidence exists.

## 3. Identifier reconciliation

The owner-approved administrative MNR crosswalk does not make story, actor, persona, or use-case identifiers canonical. The latest MNR-004.05 brief and existing Section 8 use overlapping `UC-*` and `US-*` values for different meanings. This document uses `D-UC-001`–`D-UC-030` as **temporary document-local review keys** so entries can be discussed without overwriting source identifiers. They are not approved canonical IDs.

| Source inventory | Candidate scope | Treatment here |
|---|---|---|
| Latest MNR-004.05 brief | 30 use cases | Primary coverage input; source IDs retained in the inventory. |
| Existing Section 8 | 20 core-oriented use cases | Semantically merged into the 30 review entries; source IDs retained in the crosswalk. |
| Handbook and FR drafts | Different requirement namespaces and gaps | Mapped provisionally; no conflict or gap is resolved here. |

The existing inventory’s pause/resume, cancellation, execution limits, historical run visibility, local-first behavior, and accessibility details are attached to relevant candidate flows rather than silently dropped. Their final requirement coverage and priority remain review items.

In particular, prior Section 8 UC-020 (accessible core interactions) is a cross-cutting condition for applicable recording, editing, approval, and result-review flows; it is not an additional standalone case in this consolidated count.

## 4. System boundary and actors

The current product direction is a proposed single-user, local-first browser workflow tool. One human may perform several roles. Actor distinctions do not establish separate accounts, enterprise access control, microservices, or deployed modules.

| Temporary actor key | Actor | Responsibility and boundary |
|---|---|---|
| A-01 | Authorized local user | Initiates recording, manages workflows, starts runs, and inspects outcomes within granted permissions. |
| A-02 | Human approver | Reviews and explicitly approves or rejects a specific protected repair; may be the same person as A-01. |
| A-03 | Browser environment | Supplies the permitted browser context; it does not grant MANORAX permission. |
| A-04 | Target website | Receives permitted browser interactions and supplies page results; its behavior may change or be unavailable. |
| A-05 | Execution runtime | Proposed system responsibility for validated supported operations; not a separately approved service. |
| A-06 | Local persistence and file environment | Proposed storage/resource boundary for allowed definitions and artifacts; implementation is not selected. |
| A-07 | Verification mechanism | Proposed system responsibility for comparing actual results with defined expectations. |
| A-08 | Optional AI provider | Optional external actor only if later approved; cannot grant permission or replace deterministic controls. |

Internal product responsibilities are not modeled as independent external actors. Desktop/mobile, collaboration, cloud execution, and marketplace actors remain future concepts.

## 5. Provisional personas and user needs

Every persona below is a **hypothesis**. No names, demographic facts, employer details, quotations, or research findings are asserted.

| Temporary persona key | Candidate user type | Possible goal or difficulty | Evidence status |
|---|---|---|---|
| P-01 | Software developer | Reuse browser procedures and understand supported failures. | Hypothesis; no validated demand. |
| P-02 | QA engineer | Repeat controlled browser scenarios and verify outcomes. | Hypothesis; no participant evidence. |
| P-03 | Operations professional | Reuse administrative browser steps and check report outputs. | Hypothesis; W-01 suitability does not validate this audience. |
| P-04 | Individual productivity user | Create simple automation without writing browser scripts. | Hypothesis. |
| P-05 | Small-business operator | Simplify recurring administrative work. Sensitive business data and permissions would require explicit review. | Hypothesis; not a current validated MVP audience. |

**Primary persona:** undecided. Selecting P-03 for a convenient W-01 demonstration would not establish target-user fit. Owner decision and actual user evidence are required.

| Temporary need key | Candidate job to be done | Candidate outcome |
|---|---|---|
| J-01 | Demonstrate a repetitive browser task | Supported action information captured. |
| J-02 | Convert a demonstration into reusable automation | Valid structured workflow. |
| J-03 | Maintain a saved workflow | Valid modified definition available under an approved version policy. |
| J-04 | Repeat a browser task | Supported workflow execution. |
| J-05 | Understand progress | Truthful run and step status. |
| J-06 | Understand an unsuccessful run | Supported failure classified with useful context. |
| J-07 | Recover from an eligible target failure | Bounded repair proposal for review. |
| J-08 | Control what automation may do | Permissions and approval enforced. |
| J-09 | Confirm intended task outcome | Actual result evaluated against an expectation. |
| J-10 | Preserve a workflow improvement | Earlier definitions remain retrievable. |
| J-11 | Recover an earlier definition | Authorized historical workflow restoration. |
| J-12 | Protect private browser information | Minimum necessary capture and sanitized diagnostics. |

These jobs describe proposed needs, not validated findings or measured productivity benefits.

## 6. User goals

These candidate goals summarize intended outcomes across the proposed journeys. They remain hypotheses until supported by owner input or suitable user research.

| Temporary goal key | Candidate user goal | Related use cases |
|---|---|---|
| G-01 | Understand readiness and the permission scope before browser activity begins. | D-UC-001/002 |
| G-02 | Capture supported actions only in the intended recording session. | D-UC-002–005 |
| G-03 | Create and validate a reusable structured workflow. | D-UC-006/009 |
| G-04 | Find, inspect, and make permitted changes to saved workflows. | D-UC-007/008/010/011; requirement gap open |
| G-05 | Run the intended valid workflow version and understand its progress. | D-UC-012/013 |
| G-06 | Understand why a supported execution failed and whether repair analysis is eligible. | D-UC-014/015 |
| G-07 | Review, approve, or reject a bounded repair while retaining control. | D-UC-016–020 |
| G-08 | Know whether the actual expected outcome was achieved. | D-UC-021–023 |
| G-09 | Preserve prior workflow definitions and restore an earlier definition when authorized. | D-UC-024/025 |
| G-10 | Keep browser data and operations within authorized privacy and permission boundaries. | D-UC-026–029 |
| G-11 | Understand incomplete or interrupted runs without unsafe replay. | D-UC-030 |

## 7. User journeys

### UJ-A — Record and execute a workflow

1. The user reviews readiness and the required browser permission scope.
2. The user explicitly starts recording in the authorized context.
3. Supported actions are captured in order; unsupported actions and prohibited sensitive values are handled under approved policy.
4. The user stops recording; subsequent interactions are outside that recording.
5. The user requests structured workflow generation and reviews validation feedback.
6. The user inspects and edits supported fields if that capability is approved; valid changes follow the version policy.
7. The user selects an exact workflow version and requests execution.
8. MANORAX validates the definition, inputs, and permissions before actions begin.
9. The user observes truthful run/step state and the applicable outcome check.
10. The final disposition distinguishes verified success from failure, cancellation, interruption, or unavailable verification.

### UJ-B — Controlled repair

1. A supported execution failure is associated with the affected run and step.
2. The system determines whether that failure is eligible for repair analysis.
3. If ineligible, no selector repair is attempted; the failure is reported.
4. If eligible, bounded candidate information is prepared within authorized context.
5. No suitable candidate or unresolved ambiguity yields abstention and a non-success disposition.
6. A bounded proposal explains the exact changed behavior and relevant uncertainty.
7. The protected action remains blocked while approval is missing or pending.
8. Rejection leaves the proposed target unexecuted and the accepted workflow unchanged.
9. Approval, if given, applies only to the current exact proposal and does not widen permissions.
10. Context and permissions are rechecked before any authorized changed-target operation.
11. The actual outcome is independently checked; repair execution alone is not success.
12. Persistence of a repair follows a separate approved workflow-version policy.

### UJ-C — Reject repair

An eligible proposal is presented; the approver rejects or withholds approval; the protected action remains blocked; the accepted workflow definition stays unchanged; and the run receives a truthful non-success or policy-defined disposition. Pending and rejected are distinct decisions.

### UJ-D — Incorrect or unavailable outcome

A valid workflow runs; the system checks current-run evidence against the expected result; missing, malformed, stale, incorrect, or unavailable evidence is reported as non-success or unverified. Action completion or file existence alone is insufficient.

### UJ-E — Version history and rollback

The user reviews an available definition, requests restoration of an earlier version, and receives an explicit result under the approved restoration policy. Earlier definitions remain unchanged. Workflow rollback does not reverse external side effects.

### UJ-F — Permission denial

A protected operation is requested; permission validation denies it; the system explains the denial with sanitized information; repair cannot bypass the denial; the final disposition is not success.

### UJ-G — Optional AI unavailable

If later approved as an NFR, mandatory deterministic core behavior remains available when optional AI is disabled or unavailable. Local-first behavior does not mean an external target website works offline.

### UJ-H — Interruption

An active execution is interrupted; its incomplete state is identifiable; it is not reported as success; resumption or restart does not blindly replay a possibly completed side effect. Exact cancellation, restart, and persistence behavior remains unresolved.

## 8. Consolidated use-case inventory

All priority labels are proposed. `D-UC-*` keys are temporary review labels only. The “brief ID” refers to the latest owner-supplied MNR-004.05 inventory; “Section 8 ID” refers to the prior repository draft. Their source IDs remain provisional.

| Review key | Use case | Actor | Proposed priority | Related owner FR | Source references |
|---|---|---|---|---|---|
| D-UC-001 | Open workspace and check readiness | A-01 | Supporting / P0 candidate | FR-003, FR-012 | Brief UC-001; prior UC-001 partially overlaps readiness. |
| D-UC-002 | Start and control authorized recording | A-01, A-03 | P0 candidate | FR-001, FR-012 | Brief UC-002; prior UC-001/002. |
| D-UC-003 | Capture supported navigation | A-01, A-03 | P0 candidate | FR-001 | Brief UC-003; prior UC-002. |
| D-UC-004 | Capture supported browser interactions | A-01, A-03 | P0 candidate | FR-001 | Brief UC-004; prior UC-002. |
| D-UC-005 | Stop recording and close capture scope | A-01, A-03 | P0 candidate | FR-001 | Brief UC-005; prior UC-002. |
| D-UC-006 | Generate a structured workflow | A-01, A-05 | P0 candidate | FR-002 | Brief UC-006; prior UC-003. |
| D-UC-007 | Inspect a generated workflow | A-01 | P0 candidate | FR-002; management gap | Brief UC-007; prior UC-004. |
| D-UC-008 | Edit supported workflow fields | A-01 | P0 candidate; coverage unresolved | FR-002; management gap | Brief UC-008; prior UC-004. |
| D-UC-009 | Validate workflow definition | A-05 | P0 candidate | FR-002, FR-012 | Brief UC-009; prior UC-003. |
| D-UC-010 | Save workflow under version policy | A-01, A-06 | P0 candidate | FR-002, FR-009 | Brief UC-010; prior UC-013. |
| D-UC-011 | Open an existing workflow | A-01, A-06 | P0 candidate; coverage unresolved | FR-002; management gap | Brief UC-011; prior UC-004. |
| D-UC-012 | Execute a selected workflow | A-01, A-05 | P0 candidate | FR-003, FR-007, FR-012 | Brief UC-012; prior UC-006. |
| D-UC-013 | Monitor execution progress | A-01, A-05 | P0 candidate | FR-011 | Brief UC-013; prior UC-007. |
| D-UC-014 | Detect and classify supported failure | A-05 | P0 candidate | FR-004, FR-011 | Brief UC-014; prior UC-008. |
| D-UC-015 | Assess repair eligibility | A-05 | P0 candidate | FR-004, FR-012 | Brief UC-015; prior UC-008. |
| D-UC-016 | Discover bounded alternative targets | A-05, A-03 | P0 candidate | FR-005, FR-012 | Brief UC-016; prior UC-009. |
| D-UC-017 | Review a repair proposal | A-01, A-02 | P0 candidate | FR-006, FR-008 | Brief UC-017; prior UC-010. |
| D-UC-018 | Approve the exact current repair | A-02 | P0 candidate | FR-008, FR-012 | Brief UC-018; prior UC-010. |
| D-UC-019 | Reject or withhold repair approval | A-02 | P0 candidate | FR-008 | Brief UC-019; prior UC-010. |
| D-UC-020 | Execute an authorized bounded repair | A-05 | P0 candidate | FR-003, FR-006, FR-008, FR-012 | Brief UC-020; prior UC-011. |
| D-UC-021 | Verify actual workflow outcome | A-07 | P0 candidate | FR-007 | Brief UC-021; prior UC-005/012. |
| D-UC-022 | Review incorrect or unavailable outcome | A-01, A-07 | P0 candidate | FR-007, FR-011 | Brief UC-022; prior UC-012. |
| D-UC-023 | Review final execution result and history | A-01 | P0 candidate | FR-011 | Brief UC-023; prior UC-017. |
| D-UC-024 | Review workflow version history | A-01, A-06 | P0 candidate | FR-009 | Brief UC-024; prior UC-013. |
| D-UC-025 | Restore an earlier workflow definition | A-01, A-06 | P0 candidate | FR-010, FR-012 | Brief UC-025; prior UC-014. |
| D-UC-026 | Handle permission denial | A-05 | P0 candidate | FR-012 | Brief UC-026; prior UC-016. |
| D-UC-027 | Prevent prohibited sensitive-data capture | A-03, A-05 | P0 candidate | FR-001, FR-012 | Brief UC-027; prior privacy flows. |
| D-UC-028 | Reject invalid workflow execution request | A-01, A-05 | P0 candidate | FR-002, FR-003, FR-012 | Brief UC-028; prior validation flows. |
| D-UC-029 | Operate core without optional AI | A-01, A-08 | P0 supporting candidate | FR-003; NFR-01 proposal | Brief UC-029; prior UC-019. |
| D-UC-030 | Handle cancellation, interruption, and restart safely | A-01, A-05 | P0 candidate; policy unresolved | FR-003, FR-011; NFR-02 proposal | Brief UC-030; prior UC-015/018. |

## 9. Detailed interaction specifications

The following specifications use the temporary review keys above. Requirements are candidate statements. Unless a scenario says otherwise, every use case requires a current authorized context; malformed or unsupported inputs fail closed; sensitive data is minimized; actual outcomes are reported truthfully; and successful product behavior has not been tested.

### D-UC-002/003/004/005 — Record supported browser actions

**Actor/trigger:** A-01 explicitly starts recording, then performs supported actions in an authorized browser context.
**Preconditions/inputs:** Recording permission and browser scope are established; the action is in the eventual approved support policy.
**Success flow:** system confirms recording state → captures supported events and necessary target information → preserves order → user stops → system ends capture.
**Alternatives/exceptions:** pause/resume is available only if adopted; denied scope blocks capture; unsupported events are identified or rejected under policy; empty/incomplete recordings are not executable workflows.
**Postcondition:** recorded data is available for generation, not presumed to be a valid workflow.
**Acceptance:** after stop (and while paused, if supported), later activity does not enter the recording; prohibited credential values do not appear in workflow data or ordinary diagnostics.
**Open:** action catalog, tab scope, pause semantics, sensitive-field policy, and capture error behavior.

### D-UC-006/009/028 — Generate and validate workflow

**Actor/trigger:** A-01 requests generation from supported recorded events.
**Preconditions/inputs:** supported source events or another explicitly authorized workflow input.
**Success flow:** system validates input → represents supported actions in order → validates the resulting structured definition → presents it for inspection.
**Alternatives/exceptions:** empty, malformed, incomplete, unsupported, or unrestricted executable input is rejected; validation does not execute browser actions.
**Postcondition:** only a valid candidate definition is available for approved management/execution.
**Acceptance:** invalid definitions cannot proceed to execution; valid source ordering and meaning are preserved.
**Open:** final schema, action set, and whether imports are in scope.

### D-UC-007/008/010/011 — Inspect, edit, and save workflow

**Actor/trigger:** A-01 opens a saved workflow or requests a permitted edit.
**Preconditions/inputs:** workflow exists and user is authorized for the requested operation.
**Success flow:** system presents supported fields → user makes an allowed change → system validates → user confirms save → result follows approved revision policy.
**Alternatives/exceptions:** invalid field/action, permission expansion, or persistence failure rejects the change and preserves the last accepted definition; historical versions are not silently overwritten.
**Acceptance:** invalid modifications are not made executable; prior accepted definitions remain retrievable.
**Open:** FR parent coverage for management, archive/delete behavior, and whether editing is mandatory in the MVP.

### D-UC-012/030 — Execute, cancel, or inspect interrupted run

**Actor/trigger:** A-01 requests execution or cancellation; interruption may be unexpected.
**Preconditions/inputs:** exact workflow version, required inputs, supported runtime, and current permissions are checked before side effects.
**Success flow:** system creates a traceable run → performs supported steps in order → exposes observed progress → applies outcome verification → reports a terminal disposition.
**Alternatives/exceptions:** invalid workflow/inputs or denied permission block start; unsupported operation fails safely; cancellation follows a future approved stop policy; interrupted or uncertain side effects do not trigger blind replay.
**Acceptance:** no invalid/unauthorized run begins; no cancelled/interrupted/unverified run is reported as verified success.
**Open:** timeouts, concurrency, retry, cancellation acknowledgement versus termination, restart, idempotency, and run state persistence.

### D-UC-013/014/015 — Monitor and classify failure

**Actor/trigger:** A-01 observes a run; A-05 detects an unsuccessful condition.
**Success flow:** expose run/step identity and observed state → associate failure with relevant step → classify only supported failure types → determine repair eligibility separately.
**Alternatives/exceptions:** unknown or ambiguous failures remain unknown/unsupported; permission, authentication, network, invalid-workflow, and unsupported-action failures do not become selector-repair opportunities.
**Acceptance:** terminal results reflect observations; diagnostics exclude prohibited secrets and unrelated personal information.
**Open:** exact failure taxonomy and permitted historical log retention.

### D-UC-016/017 — Discover candidates and prepare proposal

**Actor/trigger:** A-05 considers candidate discovery only after an eligible supported target failure.
**Preconditions/inputs:** discovery permitted within the authorized page/context; original workflow and failure context available.
**Success flow:** inspect bounded permitted candidate attributes → report candidate evidence/ambiguity → present a bounded proposal with original and proposed target, affected workflow/version/step, explanation, uncertainty, and expected verification.
**Alternatives/exceptions:** ineligible failure, no candidate, ambiguity, or out-of-scope candidate yields abstention; discovery alone does not execute a candidate.
**Acceptance:** candidate or proposal generation cannot cause the changed action or mutate the accepted workflow.
**Open:** candidate policy, ranking/thresholds, and evidence fields.

### D-UC-018/019/020 — Approve, reject, and execute repair

**Actor/trigger:** A-02 explicitly reviews a current proposal.
**Preconditions/inputs:** proposal is valid, eligible, and permission scope remains available.
**Success flow:** system presents exact proposed change and limitations → records approval/rejection → on approval rechecks proposal context and permissions → executes only the approved bounded operation.
**Alternatives/exceptions:** pending/rejected/missing/stale/changed/duplicate/mismatched approval blocks the protected action; permission denial always blocks, regardless of approval.
**Acceptance:** approval binds only to the reviewed proposal and cannot authorize unrelated behavior or permanent persistence by itself.
**Open:** approver identity, expiration, revocation, persistence of decisions, and post-failure continuation.

### D-UC-021/022 — Verify actual outcome

**Actor/trigger:** A-07 evaluates the expected result after the applicable execution condition.
**Preconditions/inputs:** approved verification definition and permitted current-run observations.
**Success flow:** associate observations with the current run → compare against defined expectations → expose passed/failed/unavailable conditions.
**Alternatives/exceptions:** missing, malformed, stale, incorrect, or unverifiable output is non-success or unverified; file existence or browser action completion alone is insufficient.
**Acceptance:** incorrect output is never reported as verified success; prior-run artifacts do not satisfy a current-run condition.
**Open:** oracle ownership, provenance, artifact types, and result retention.

### D-UC-023/024/025 — Review history and restore definition

**Actor/trigger:** A-01 inspects a run/version or requests restoration.
**Preconditions/inputs:** records are available and user has permission.
**Success flow:** display the exact workflow version/run relationship → user selects an available earlier definition → system validates and applies the future-approved restoration policy → report actual result.
**Alternatives/exceptions:** unavailable or unauthorized version request makes no change; restoration failure preserves prior definitions.
**Acceptance:** historical definitions remain unchanged and retrievable; subsequent runs identify the version used. Rollback does not reverse external effects.
**Open:** active-pointer versus new-revision restoration and retention.

### D-UC-026/027/029 — Permission, privacy, and optional AI

**Actor/trigger:** user or workflow requests protected operation; recording encounters prohibited sensitive input; optional AI is unavailable.
**Success behavior:** independently evaluate permission; block outside-scope action; exclude prohibited sensitive values from ordinary persisted data/diagnostics; keep mandatory core independent of optional AI if that candidate NFR is approved.
**Acceptance:** approval cannot override unrelated permission denial; unavailable optional AI does not create a mandatory runtime dependency.
**Open:** final threat model, sensitive-data policy, and network/data-flow design.

## 10. End-to-end scenario inventory

All IDs are temporary owner-brief references, not established test IDs. Every scenario is **NOT RUN**.

| Scenario reference | Stimulus | Expected disposition |
|---|---|---|
| E2E-SC-001 | Record, generate, save, and execute supported workflow | Verified success only if actual expected outcome passes. |
| E2E-SC-002 | Edit and execute workflow | Valid edit; prior version preserved. |
| E2E-SC-003 | Eligible failure with approved repair | Exact proposal revalidated and actual outcome verified. |
| E2E-SC-004 | Eligible failure with rejected repair | Proposed action remains blocked. |
| E2E-SC-005 | No suitable candidate | Explicit safe failure. |
| E2E-SC-006 | Ambiguous candidates | No silent target selection. |
| E2E-SC-007 | Stale/changed proposal or approval | Prior approval rejected. |
| E2E-SC-008 | Incorrect output after actions complete | Verification failure; not success. |
| E2E-SC-009 | Missing or stale output artifact | Reject as current-run evidence. |
| E2E-SC-010 | Restore historical version | Intended definition reported; history preserved. |
| E2E-SC-011 | Unauthorized operation | Block and report permission denial. |
| E2E-SC-012 | Sensitive input encountered | Prohibited value excluded. |
| E2E-SC-013 | Optional AI unavailable | Core behavior remains available if approved. |
| E2E-SC-014 | Execution interrupted | Explicit incomplete state; no blind replay. |
| E2E-SC-015 | Malformed or unrestricted workflow | Reject before execution. |
| E2E-SC-016 | Repair executes but final outcome is wrong | Verification fails; repair is not success. |

### W-01 synthetic demonstration candidate

W-01 may illustrate recording, workflow validation, baseline execution, controlled selector mutation, proposal review, human approval, output verification, and revision history **only after** the fixture and requirements are approved and executable. It is not the owner’s confirmed workflow, a validated user need, or an existing working demo. Do not invent fixture routes, data, or expected CSV values in these documents.

## 11. Proposed interface interaction inventory

These are interaction needs, not wireframes or approved screen architecture: workspace/readiness; recording controls; recording review; workflow list; workflow inspection/editing; save/version controls; execution initiation; run monitoring; failure details; repair review; approval/rejection; outcome verification; history; restoration; permissions/privacy messaging; invalid/interrupted run detail. Views may be combined during later design.

## 12. Traceability and open decisions

| Owner FR draft | Candidate interaction coverage |
|---|---|
| FR-001 | D-UC-002–005, D-UC-027 |
| FR-002 | D-UC-006–011, D-UC-028; workflow management remains a gap |
| FR-003 | D-UC-012, D-UC-020, D-UC-030 |
| FR-004 | D-UC-014–015 |
| FR-005 | D-UC-016 |
| FR-006 | D-UC-017, D-UC-020 |
| FR-007 | D-UC-021–022 |
| FR-008 | D-UC-017–020 |
| FR-009 | D-UC-010, D-UC-024 |
| FR-010 | D-UC-025 |
| FR-011 | D-UC-013–014, D-UC-023, D-UC-030 |
| FR-012 | D-UC-001–002, D-UC-015, D-UC-026–028 |

Links are provisional and do not constitute the full MNR-005.04 traceability matrix. Handbook FR-01–FR-12 remain separate. NFR mapping refers only to proposed NFR-01–NFR-07 in Section 4; no proposed threshold is approved here.

Open decisions: primary persona; workflow management parent coverage; supported actions; import/archive scope; permission ownership; sensitive-data policy; repair eligibility and ambiguity; approval staleness/revocation; cancellation/retry/restart/idempotency; verification oracle and artifact provenance; version restoration/retention; optional AI/data flow; priority and MVP boundary; acceptance-ID convention.

## 13. Dependencies, review, and handover

Preserve all DEP-001–DEP-014 states from the current [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md), all applicable HRC conflicts, BLK findings, and NO-GO phase status. In particular, DEP-002/003/004/006/007/008/010/011/012/014 remain open or in progress as registered; DEP-001 and DEP-013 have only their recorded scoped resolutions; DEP-009 is owner-approved only for its stated scope.

For MNR-004.06, carry forward these proposed inputs: persona validation is absent; PRD/SRS/FR/NFR approval is pending; 30 use cases and 69 stories are candidate counts; all identifiers remain provisional; workflow management and extraction gaps remain; P0/P1/P2 labels need reconciliation; E2E scenarios are unrun; W-01 is synthetic; and formal Phase 002 entry remains NO-GO.

**Approval:** pending. **Implementation/testing:** not performed. **Formal MNR-004.06 handover:** not issued; this section provides planning inputs only.
