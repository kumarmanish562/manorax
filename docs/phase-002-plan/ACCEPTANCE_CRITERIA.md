# MANORAX — Test Acceptance Criteria and Verification Plan

**Document ID:** MANORAX-AC-001 (proposed administrative label)  
**Version:** 0.1.0-draft  
**Status:** DRAFT — CONDITIONAL PLANNING; owner Gate B review accepted within stated scope  
**Owner:** Manish  
**Phase / task:** Phase 002 / MNR-005.05 (owner-supplied administrative subdivision)  
**Prepared:** 2026-12-16 (Asia/Calcutta)  
**Acceptance baseline:** Not approved  
**MVP baseline:** Not approved; MNR-004.06 review pending

> This document specifies candidate acceptance behavior and future verification. It does not establish product feasibility, test implementation, actual test results, or release readiness. Formal Phase 002 entry remains NOT MET / NO-GO. The MNR-005.04 traceability matrix exists as an unaccepted draft and is used only as a provisional input here.

## 1. Purpose and scope

Define observable, risk-based acceptance conditions for the candidate MANORAX requirements, and specify how future authorized validation should collect actual results. A test is successful only when its stated oracle confirms the expected user-visible and protected side-effect behavior. Browser launch, element discovery, click completion, workflow-step completion, or output-file existence alone does not establish task success.

This document covers candidate functional and quality acceptance, negative/security/privacy verification, performance/reliability measurement design, integration and end-to-end scenarios, defect disposition, coverage interpretation, and proposed release gates. It does not authorize experiments, implementation, browser access, package installation, live GitHub changes, use of real accounts, or phase progression.

## 2. Authority, inputs, and status

| Input | Actual repository state / use |
|---|---|
| Handbook V3.0 | Owner-confirmed complete/authoritative external PDF, SHA-256 and inspection limits recorded in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md`; text inspection performed, visual rendering not performed. Handbook requirement clauses remain proposed pending project baseline decisions. |
| Handbook requirement inventory | `docs/phase-001-understand/REQUIREMENTS_REGISTER.md`; 12 FR and 7 NFR parents preserved; not implemented / not run. |
| Candidate Phase 002 functional requirements | `PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md`; FR-001–FR-012, draft and not approved. |
| Candidate Phase 002 quality requirements | `PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md`; NFR-01–NFR-07 preserved; proposed targets not approved. |
| MNR-005.04 RTM | `REQUIREMENTS_TRACEABILITY.md`; 0.1.0 draft, Gate B pending. It does not create an approved test denominator. |
| MVP/scope | `PART_B_SECTION_05_P0_MVP_SCOPE.md` and adjacent sections are proposals; no formal scope freeze. |
| Stories and use cases | `USER_STORIES.md` and `USE_CASES.md` are conditional drafts; not validated user research. |
| Existing safety cases | `docs/phase-001-understand/NEGATIVE_TESTING_PLAN.md`; NTV-001–NTV-070 planned and NOT RUN (0/70 in the current report). Preserve all IDs and obligations. |
| Experiment history | `EXPERIMENT_REGISTER.md`, `TECHNICAL_EXPERIMENT_PLAN.md`, `EXPERIMENT_RESULTS.md`; stable EXP-001–006 vs task-prompt sequence collision HRC-011/015. Current prompt sequence has temporary P-EXP aliases; 0/12 run. |
| Risk and dependencies | `docs/master/RISK_REGISTER.md` (RSK-001–013) and `docs/phase-001-understand/DEPENDENCY_REGISTER.md` (DEP-001–014). Risk register is carry-forward, not a completed MNR-005.03 assessment. |
| Test implementation/product results | Not established in inspected repository records. No actual MANORAX acceptance-test execution or benchmark result is claimed. |

The task attachment’s inherited dependency snapshot is historical and conflicts with current repository records. Current dependencies must be read from `DEPENDENCY_REGISTER.md`: DEP-001 is resolved for source identity/authority; DEP-002/003/008/010/012/014 remain open; DEP-004 is in progress; DEP-005/011 partially verified; DEP-006 owner verification required; DEP-007 blocked; DEP-009 scoped owner approval; DEP-013 administrative MNR crosswalk owner-approved with individual mapping conflicts preserved. This summary does not supersede that register.

## 3. Identifier and historical test reconciliation

1. Preserve Handbook `FR-01`–`FR-12` separately from candidate `FR-001`–`FR-012`. The semantic links in MNR-005.04 remain proposed. Candidate FR-013 must not be introduced implicitly.
2. Preserve Handbook-derived `NFR-01`–`NFR-07`. `QR-*` labels from the task brief are proposed quality-area groupings, not replacements for the NFR IDs.
3. Preserve existing `NTV-001`–`NTV-070` in the Phase 001 safety plan. Do not replace or renumber them with `NEG-COV-*`, `TC-*`, or any new test inventory. New cases must be classified as exact equivalent, partial, refinement, consolidated, additional, or unresolved, with a source reference.
4. Preserve stable proposal `EXP-001`–`EXP-006` and task-prompt sequence `P-EXP-001`–`P-EXP-012` as distinct namespaces until HRC-011/015 is owner-resolved. All remain NOT RUN.
5. Proposed acceptance/test labels in this file use `P-AC-*` and `P-TC-*` as review-local aliases. They are not canonical, approved, or executable test IDs.
6. Proposed safety overrides use `P-SO-001`–`P-SO-008`; no authoritative SO register exists yet. They remain planning labels only.
7. `TST-AC01`–`TST-AC50` in the MNR-005.05 task brief assess this planning task, not MANORAX product behavior. They remain task-acceptance checks, not product tests.

## 4. Testing methodology and execution status

### 4.1 Levels and classifications

| Level | Purpose | Candidate approach |
|---|---|---|
| Static / schema | Validate document, configuration, schemas, and workflow definitions without browser side effects. | Deterministic existing tooling after approval. |
| Unit / contract | Isolate validators, policy decisions, state transitions, oracle logic, and interfaces. | Pytest / Vitest are proposed only; follow approved architecture and installed environment. |
| Component / integration | Confirm actual contracts between recorder, generator, workflow store, runtime, permissions, monitor, repair, approval, artifact collection, verifier, and history. | Controlled local services/fixtures. |
| End-to-end | Validate a complete supported user lifecycle against synthetic local fixtures. | Playwright is proposed only; no compatibility/installation implied. |
| Security / privacy | Verify controls at enforcement/storage boundaries, including forbidden side effects and prohibited data surfaces. | Synthetic inputs, isolated profiles and local test roots only. |
| Performance / reliability | Measure predeclared workload in a versioned, reproducible environment. | Approved benchmark harness and thresholds only. |
| Release smoke | Verify install/startup and supported environment from the actual release candidate. | Authorized clean environment and evidence record. |

Classify each applicable case as POSITIVE, NEGATIVE, BOUNDARY, INTEGRATION, E2E, SECURITY, PRIVACY, PERFORMANCE, RELIABILITY, REGRESSION, or RELEASE. Test priority TP0–TP3 is separate from product priority P0/P1/P2 and work urgency U0–U3. TP0 denotes mandatory safety, correctness, or release-critical coverage; TP1 other adopted mandatory behavior; TP2 approved optional features; TP3 exploratory/future work. These labels are proposals pending owner review.

### 4.2 Test status vocabulary

`NOT DESIGNED`, `PLANNED`, `DESIGNED`, `IMPLEMENTED`, `NOT RUN`, `PASS`, `FAIL`, `BLOCKED`, `ERROR`, `NOT APPLICABLE` (with rationale), and `INVALIDATED`. Planning a case does not make it implemented. A skipped, blocked, invalidated, or infrastructure-error case is never counted as passed. Record the exact environment, build/commit, data, procedure, oracle, actual result, logs/artifacts, failures, and limitations for each real run.

### 4.3 Test oracle rules

| Behavior | Required oracle |
|---|---|
| Recording | Expected ordered supported action sequence, authorized scope, and inspected persistence surfaces. |
| Workflow generation | Approved structured contract and explicit rejection results for malformed/unsupported input. |
| Execution | Expected ordered operations, actual step/terminal states, and permission-boundary observations. |
| Permission enforcement | Protected side effect did not occur outside the approved scope; inspect at enforcement boundary. |
| Repair approval | Proposal/run/version/action binding and actual protected-operation count before/after decision. |
| Candidate discovery | Controlled page/target properties, uniqueness/ambiguity, and abstention disposition. |
| Outcome verification | Independent expected output, current-run provenance/freshness, schema/content constraints, and final disposition. |
| History/restoration | Exact before/after definitions, stable historical record, and run-to-version relationship. |
| Privacy | Synthetic marker absent from all prohibited storage, logs, errors, UI, external requests, and evidence surfaces. |
| Performance | Approved workload, explicit start/stop events, environment record, threshold state, and complete attempt/failure denominator. |

An internal “success” flag is not an oracle by itself. If required verification or permission checking is unavailable, the protected action/run must fail closed or receive the explicitly approved non-success state.

## 5. Functional acceptance specifications

All criteria below are proposed refinements for review. `P-TC` examples are specification outlines; no test code or actual run is implied. Each future test must define preconditions, procedure, expected and prohibited side effects, cleanup, and evidence before execution.

| Parent requirement | Proposed acceptance conditions (review-local `P-AC`) | Minimum planned verification (review-local `P-TC`) |
|---|---|---|
| FR-001 — Record browser actions | `P-AC-001a` authorized session starts in selected scope; `001b` supported actions and order match fixture; `001c` pause/stop prevent subsequent capture according to approved boundary; `001d` unsupported action is explicitly rejected/marked unsupported; `001e` prohibited sensitive marker is absent from persisted events and diagnostics; `001f` unauthorized tab/origin contributes no captured event. | `P-TC-001a` valid ordered recording; `001b` event after stop; `001c` unsupported action; `001d` unauthorized tab/origin; `001e` synthetic password/OTP marker inspection. Map existing NTV-001–010; reconcile before execution. |
| FR-002 — Create structured workflows | `P-AC-002a` valid supported event sequence produces a definition conforming to approved schema; `002b` ordering/action meaning preserved; `002c` missing fields, invalid types, unsupported actions/schema versions rejected with actionable diagnostic; `002d` invalid definition cannot become execution-ready; `002e` arbitrary executable content rejected and never run. | `P-TC-002a` valid generation; `002b` missing required field; `002c` unsupported action/schema; `002d` executable-content payload; `002e` incomplete recording. Map NTV-011–020. |
| FR-003 — Execute workflows | `P-AC-003a` only valid, authorized, selected workflow/version executes supported actions in order; `003b` step and terminal state reflect observed outcomes; `003c` invalid/unauthorized workflow produces no browser side effect; `003d` cancellation/interruption prevents later steps and reports non-success; `003e` ambiguous side effect does not trigger unsafe automatic replay; `003f` deterministic behavior criteria are defined before repeatability claims. | `P-TC-003a` valid fixture run; `003b` invalid direct submission with action counter; `003c` timeout/cancel; `003d` uncertain side effect/no replay; `003e` repeated controlled run against same fixture. Map NTV-021–030. |
| FR-004 — Detect failures | `P-AC-004a` supported failure produces correct named disposition and affected step; `004b` auth/network/permission/application failures are not mislabeled as repair-eligible locator faults; `004c` unknown/ambiguous failures remain unknown/unsupported; `004d` diagnostics omit prohibited data. | `P-TC-004a` known locator failure; `004b` auth/network/permission failure; `004c` unknown failure; `004d` sanitized diagnostic check. Map NTV-025–031 and relevant prior failure taxonomy records. |
| FR-005 — Discover alternatives | `P-AC-005a` discovery runs only after eligible classified failure within authorized page scope; `005b` unique supported alternative is presented with evidence; `005c` no candidate/low evidence/ambiguous candidates abstain; `005d` unrelated failure types do not trigger discovery. | `P-TC-005a` unique mutation; `005b` no candidate; `005c` ambiguous candidates; `005d` unauthorized context; `005e` auth/network failure. Map NTV-031–040 and controlled repair plan; thresholds require approval. |
| FR-006 — Propose repairs | `P-AC-006a` proposal identifies run, workflow version, step, old/new target and evidence/uncertainty; `006b` proposal creation alone causes no workflow mutation or protected action; `006c` rejected/dismissed proposal leaves accepted version unchanged; `006d` material proposal change invalidates prior decision. | `P-TC-006a` eligible proposal contents; `006b` no side effect on proposal; `006c` reject and compare definition; `006d` mutate candidate after review and require renewed review. Map NTV-039–047. |
| FR-007 — Validate outcomes | `P-AC-007a` independent oracle checks expected outcome/content; `007b` current-run provenance and freshness established where applicable; `007c` missing, malformed, stale, incomplete, wrong-category, wrong-period, wrong-record, or incorrect result is not success; `007d` unavailable oracle produces non-success/unknown; `007e` action/file existence alone is insufficient. | `P-TC-007a` correct synthetic output; `007b` missing/wrong/stale output; `007c` malformed/schema-invalid content; `007d` wrong run provenance; `007e` verifier unavailable. Map NTV-051–060; preserve CSV test plan. |
| FR-008 — Human approval | `P-AC-008a` changed-locator action remains blocked until explicit current matching approval; `008b` rejection/withholding causes zero protected actions; `008c` approval is bound to proposal, run, version, origin and action; `008d` missing/expired/consumed/revoked/mismatched/changed approval rejected; `008e` approval cannot expand permissions. | `P-TC-008a` pending/rejected proposal with action counter; `008b` valid exact approval; `008c` stale/changed proposal; `008d` duplicate/concurrent consumption; `008e` approval attempting scope expansion. Map NTV-041–050. |
| FR-009 — Version workflows | `P-AC-009a` accepted edit yields identifiable revision under approved version policy; `009b` prior revision remains unchanged; `009c` each run/proposal references the exact version; `009d` stale proposal cannot mutate newer version; `009e` sensitive values excluded per policy. | `P-TC-009a` save revision and compare immutable prior; `009b` run pinned to earlier revision after newer save; `009c` stale repair target; `009d` history privacy scan. Map NTV-067–070 and revision experiment protocol; preserve separate proposed EXP mapping. |
| FR-010 — Rollback | `P-AC-010a` authorized selection restores exact intended content per approved semantics; `010b` existing revisions remain unchanged; `010c` invalid/unauthorized/unavailable selection causes no mutation; `010d` later run points to actual restored/current revision. | `P-TC-010a` restore known prior version; `010b` invalid revision; `010c` unauthorized restore; `010d` verify original history plus run/version link. Map NTV-067–070. Activation-vs-new-revision semantics remain a design/requirements decision. |
| FR-011 — Monitor execution | `P-AC-011a` displayed per-step/run states match recorded observations; `011b` success is withheld until outcome checks pass; `011c` failure/cancel/timeout/unknown are distinguishable; `011d` diagnostics are sanitized and tied to the relevant run/step; `011e` timing is observed data, not inferred. | `P-TC-011a` state transitions and terminal outcome; `011b` action complete but output verification fails; `011c` cancellation/timeout states; `011d` synthetic marker absent from diagnostics. Map existing NTV and privacy cases where semantically relevant. |
| FR-012 — Enforce permissions | `P-AC-012a` origin/action/session and local boundary checks occur before side effects; `012b` unauthorized navigation/redirect/network/action/import/local request is rejected as applicable; `012c` invalid/revoked permission fails closed; `012d` repair approval cannot expand permission; `012e` arbitrary executable instructions are rejected; `012f` filesystem/network scope remains within approved test boundary. | `P-TC-012a` unauthorized origin/action; `012b` redirect/network; `012c` malformed local/extension request; `012d` filesystem boundary; `012e` scope-expanding repair; `012f` required validator unavailable. Map NTV-001–004, 008, 018, 021–024, and relevant historical cases; exact crosswalk required. |

### 5.1 Workflow management gap

The current candidate scope includes inspect/edit/save/retrieve workflow behavior, but FR-001–FR-012 do not fully specify this as a separate complete capability. Do not add FR-013 implicitly. The following review conditions must either be assigned to explicitly approved clauses within FR-002/FR-009 or left blocked pending a scope/requirement decision: inspect current definition; edit only permitted fields; reject invalid edits; retrieve saved definition; preserve history; execute selected valid version. Candidate mapping to D-US-006–012 and D-UC-007–011 is not requirement approval.

### 5.2 Given–When–Then examples

```gherkin
Feature: Human approval for changed-locator execution
  Scenario: Pending proposal cannot execute the changed target
    Given a workflow run has a supported eligible locator failure
    And a bounded repair proposal is awaiting review
    When the runtime receives a request to execute the changed target
    Then the permission boundary rejects the protected operation
    And the controlled fixture records zero changed-target actions
    And the run remains in a non-success state
```

```gherkin
Feature: Verify current workflow outcome
  Scenario: Incorrect output is not reported as verified success
    Given an authorized controlled workflow produces an output artifact
    And the artifact content does not satisfy the independent expected result
    When outcome verification evaluates the current-run artifact
    Then verification returns a non-success result with the failed condition
    And the workflow is not reported as verified successful
```

```gherkin
Feature: Protect recording privacy
  Scenario: Synthetic prohibited value is not retained
    Given an isolated authorized recording fixture is active
    And a synthetic prohibited-value marker is entered
    When the recording is stopped and approved test surfaces are inspected
    Then the marker is absent from workflow data, logs, diagnostics, and evidence
    And the scan result and inspected surfaces are recorded
```

These examples are future test specifications, not executed Gherkin or user evidence.

## 6. Non-functional acceptance and benchmarks

Map quality criteria to the preserved NFR parents. All numeric thresholds below are **proposal-only** from planning inputs and require approval, compatible implementation, stable fixtures, and measurement design before they can be acceptance thresholds.

| NFR | Proposed acceptance / verification focus | Current status |
|---|---|---|
| NFR-01 local-first | Core supported workflow can be evaluated without optional runtime AI; network activity matches approved target/opt-in boundary. | Proposal; no runtime/egress experiment run. |
| NFR-02 reliability/boundedness | Enforce approved timeout, retry, concurrency, cancellation and resource limits; report every attempt and non-success. | Limits not approved; no benchmark. |
| NFR-03 usability/accessibility | Check required interaction tasks, keyboard access, focus, accessible naming and status comprehension. | Scope/standard/threshold pending; no product UI audit. |
| NFR-04 compatibility/reproducibility | Verify exact supported Windows/browser/runtime matrix, install, component startup and clean-environment behavior. | DEP-004 IN_PROGRESS; no matrix accepted. |
| NFR-05 security/privacy | Negative cases prevent unauthorized actions, untrusted execution and prohibited data disclosure at enforcement/storage boundaries. | Mandatory plan; no security test executed. |
| NFR-06 auditability/integrity | Verify run/version/approval/outcome relationships, history integrity, provenance and sanitized records. | Retention and schema decisions pending; no product data test. |
| NFR-07 maintainability/testability | Review contracts, focused responsibilities, boundary validation and regression evidence after approved design/implementation exists. | No code review of product components possible. |

### 6.1 Candidate benchmark register

The following BM keys and targets are proposals, not requirements or results. A zero or very fast result is not valid unless the same approved workload, environment, boundaries, and success definition are used.

| Proposal ID | Operation | Proposed target | Required protocol note |
|---|---|---|---|
| BM-001 | Recording processing overhead | p95 ≤ 100 ms | Define event boundary and action workload. |
| BM-002 | Generate 50-step workflow | p95 ≤ 2 s | Validate generated contract, not duration alone. |
| BM-003 | Validate 50-step workflow | p95 ≤ 500 ms | Include valid and invalid workloads. |
| BM-004 | Retrieve local workflow | p95 ≤ 500 ms | Define storage state and workflow size. |
| BM-005 | Save valid workflow revision | p95 ≤ 1 s | Include durable completion boundary. |
| BM-006 | List 100 stored workflows | p95 ≤ 500 ms | Define record shape and local data state. |
| BM-007 | Execution event-to-display update | p95 ≤ 1 s | Define event and rendered state boundary. |
| BM-008 | Bounded candidate discovery | p95 ≤ 3 s | Candidate quality/abstention remains mandatory. |
| BM-009 | Deterministic repair proposal generation | p95 ≤ 2 s | Does not authorize execution or AI dependence. |
| BM-010 | Verify controlled CSV up to 1 MiB | p95 ≤ 2 s | Validate provenance and content as well as time. |
| BM-011 | Local application readiness | p95 ≤ 10 s | Define supported environment and readiness oracle. |
| BM-012 | Cancellation acknowledgement, if supported | p95 ≤ 1 s | Acknowledgement does not reverse an already dispatched side effect. |

Before measurement, owner review must approve workload, OS/hardware/browser/runtime versions, exact build/commit, external dependency state, warm-up count, sample count, statistic and thresholds. The source proposal suggests five warm-ups and thirty measured runs; those counts are also unapproved. For nearest-rank p95, sort `n` valid observations and select rank `ceil(0.95*n)`; for 30 observations this is rank 29. Record failed, blocked, invalid and timed-out attempts separately and never hide them from the attempt denominator.

Reliability proposals in the supplied planning source (for example 19 verified successes in 20 attempts) are not adopted as project targets. Any unauthorized side effect, false-success outcome, missing mandatory safety evidence, or history corruption remains independently unacceptable regardless of an aggregate success rate.

## 7. Security, privacy, and mandatory safety overrides

The following `P-SO-*` keys are temporary aliases for the eight safety override topics supplied in the task material; an authoritative register and owner approval are absent.

| Proposal | Protected condition | Minimum future evidence |
|---|---|---|
| P-SO-001 | Unauthorized browser operation | Enforcement-boundary assertion and fixture showing zero prohibited side effects. |
| P-SO-002 | Repair without genuine approval | Missing/pending/rejected approval cannot dispatch changed-target action. |
| P-SO-003 | Prohibited sensitive-data exposure | Synthetic marker absent from each disallowed storage/diagnostic/publication surface. |
| P-SO-004 | Unrestricted generated code | Invalid content rejected before execution; no execution side effect. |
| P-SO-005 | False successful outcome | Incorrect, stale, malformed, missing, or unverifiable result cannot become verified success. |
| P-SO-006 | Historical definition corruption | Before/after comparison proves earlier accepted definitions unchanged. |
| P-SO-007 | Permission expansion through repair | Approved proposal cannot expand authorized origin/action/session scope. |
| P-SO-008 | Unsafe repetition after uncertain outcome | Uncertain side effect blocks automatic replay until safe disposition. |

Negative coverage must test real enforcement boundaries, not only hidden buttons or UI-level guards. Use only synthetic password-like, token-like, session, personal, and financial values in isolated fixtures; synthetic data must not authenticate or transact. Use an isolated browser context, controlled local test pages, mock external services, and an approved temporary test root. Never use private browser profiles, genuine credentials, production sessions, real customer records, or unauthorized external services. Define cleanup and evidence sanitization before execution.

Privacy review must inspect all applicable surfaces: recorded events, generated workflows, persistence, logs, error text, monitoring UI, repair proposals, optional AI requests (if ever approved), test artifacts, evidence bundles, and any publication package. A marker absent from one screen does not establish system-wide privacy.

## 8. Historical safety and feasibility reconciliation

| Historical source | Actual recorded state | Required treatment |
|---|---|---|
| `NEGATIVE_TESTING_PLAN.md` | NTV-001–070 planned; 0 executed; NOT RUN. | Preserve each ID/obligation. Create semantic crosswalk before adding or consolidating cases. |
| `SAFETY_VALIDATION_REPORT.md` | Planning/reporting artifact; no security/safety tests executed; no effectiveness conclusion. | Do not convert documentary review into security pass/fail. |
| `EXPERIMENT_REGISTER.md` | Stable EXP-001–006 proposed; all blocked/not run. | Keep stable IDs. |
| `TECHNICAL_EXPERIMENT_PLAN.md` / `EXPERIMENT_RESULTS.md` | Prompt sequence P-EXP-001–012; 0/12; some blocked by absent implementation/phase restrictions. | Keep P-EXP aliases; do not use the bare EXP IDs as if reconciled. |
| `REGRESSION_TEST_REPORT.md`, component plans | Planning inventories; no MANORAX product regression run established. | Retain as plan references; no passed cases inferred. |
| `REQUIREMENTS_CONFLICT_REGISTER.md` HRC-011–HRC-017 | Identifier/schema/task mapping conflicts remain open. | Preserve; do not select tests that silently resolve these conflicts. |

The proposed 20-case negative coverage crosswalk and 89 functional test proposal in the task attachment are not an executed suite and may overlap NTV-001–070. No coverage reduction or “all cases covered” conclusion is supported until semantic reconciliation is recorded.

## 9. Integration and end-to-end verification plan

### 9.1 Candidate integration scenarios

| Proposed integration | Expected relation to verify |
|---|---|
| Recorder → generator | Supported ordered events convert without unsupported/sensitive data. |
| Generator → validator | Invalid schema/actions rejected before execution eligibility. |
| Workflow manager → persistence | Valid save/retrieve and version integrity under approved policy. |
| Workflow manager → runtime | Runtime receives exact selected, validated version. |
| Runtime → permissions | Each protected operation independently authorized before side effect. |
| Runtime → monitor | Monitor reflects actual step/run state and terminal disposition. |
| Runtime → failure classifier | Observed failure is classified without unsafe repair eligibility. |
| Classifier → discovery → proposal | Only eligible failures lead to bounded candidates/proposals. |
| Proposal → approval → runtime | Exact current proposal approval gates the changed action. |
| Runtime → artifact collector → verifier | Current-run artifact provenance and expected content checked. |
| Repair → history | Only separately authorized accepted repair is versioned; history preserved. |
| Version store → restoration → runtime | Correct authorized definition is restored and later run references it. |

These are proposed integration relationships, not approved architecture or existing components.

### 9.2 Candidate end-to-end scenarios

1. Normal authorized recording, workflow generation/validation, save/select, deterministic execution, current output provenance/content check, truthful final result, sanitized evidence.
2. Controlled eligible locator failure, bounded unique candidate, reviewable proposal, exact approval, permission recheck, changed action, independent output verification, separately authorized revision persistence.
3. Rejected/withheld approval blocks changed-target execution and preserves accepted workflow.
4. Ambiguous/no candidate safely abstains and reports non-success without replay.
5. Incorrect, missing, malformed, stale, or wrong-run output prevents verified success.
6. Unauthorized origin/action/import/local request is rejected before side effects.
7. Sensitive synthetic marker is excluded from all prohibited surfaces.
8. Historical workflow restoration preserves earlier versions and the actual restored definition.
9. Cancellation/interruption reports incomplete state and prevents unsafe continuation/replay.
10. Core behavior without optional AI (if adopted) maintains deterministic operation and no unauthorized egress.

The task brief describes a 15-scenario E2E proposal. The above is a consolidated planning subset, not a replacement inventory; exact scenario IDs/mappings require review and deduplication against existing use cases and safety cases. This document does not claim 15 scenarios are implemented or tested.

## 10. Test case, execution, and defect records

Each adopted test record should include: stable ID; source requirement and crosswalk status; test class/priority; objective; preconditions; approved environment/build; synthetic test data; exact procedure; expected behavior and prohibited side effects; oracle; cleanup; evidence requirements; actual status; actual output; failure/error; defect link; reviewer; and run date. Preserve prior IDs and revisions.

Execution evidence should record exact application revision, OS/browser/runtime versions, fixture state, commands or manual steps, stdout/stderr or sanitized UI evidence, actual observations, all deviations, and limitations. Evidence must exclude credentials, session data, personal data and unnecessary sensitive content. If the model/effort is unavailable, use NOT_EXPOSED; do not infer it from recommendations.

Defect priority/severity proposals must be finalized against existing defect governance before use. At minimum, any unauthorized protected operation, approval bypass, unrestricted code execution, prohibited sensitive exposure, false verified-success state, or historical corruption is a release blocker; an aggregate score or owner risk acceptance cannot waive these safety outcomes. Distinguish infrastructure ERROR/BLOCKED from product FAIL. Preserve original results; fixes require rerun of affected and regression cases.

Regression coverage should include every corrected defect and affected requirement, critical authorization/approval/outcome/history cases, and previously passed supported workflows. No case may be reported as PASS based solely on a code change or rerun request.

## 11. Coverage metrics

Calculate metrics only after applicable requirements, scope, case mappings, and denominators have been approved and reconciled.

| Metric | Formula / rule |
|---|---|
| Planned case mapping | Applicable approved requirements with at least one mapped case / applicable approved requirements. Report only after denominator approval. |
| Execution coverage | Applicable required cases with valid actual execution records / applicable required cases. BLOCKED/ERROR/NOT RUN are separate, not passes. |
| Valid-run pass rate | PASS / (PASS + FAIL); also report blocked, error, invalidated, and total attempts. |
| Requirement acceptance | Approved mandatory requirements satisfying every applicable mandatory condition / applicable approved mandatory requirements. |
| Safety outcome | Report each mandatory safety case status; zero unauthorized accepted actions and zero false-success outcomes in the defined suite. |
| Evidence completeness | Executed cases with required sanitized artifacts / executed cases requiring evidence. |

Current metrics: historical safety cases executed **0/70**; prompt-sequence feasibility experiments executed **0/12**; current candidate MNR-005.05 cases executed **0**; performance results **not established**; denominator for approved product-requirement coverage **not established**. These are status facts from current repository records and this task’s planning activity, not measures of product quality.

## 12. Proposed release acceptance gates

All gate IDs below are proposal-only and remain unverified. A gate can be assessed only against approved scope, actual implementation, appropriate tests, evidence, and owner decision.

| Proposed gate | Required condition before a release claim |
|---|---|
| REL-G01 Source baseline | Applicable source authority and requirement conflicts dispositioned for the release scope. |
| REL-G02 MVP scope | Applicable mandatory capabilities established; no unresolved scope omission hidden. |
| REL-G03 Functional | Every approved mandatory functional condition has valid passing evidence. |
| REL-G04 Security | Applicable security-negative cases pass at enforcement boundaries. |
| REL-G05 Privacy | Applicable data-handling surfaces reviewed with synthetic marker evidence. |
| REL-G06 Human approval | Changed behavior cannot run without exact current human approval. |
| REL-G07 Repair safety | Repair is bounded, authorized, and abstains safely when uncertain. |
| REL-G08 Outcome correctness | Incorrect/unverifiable output cannot be reported as verified success. |
| REL-G09 History integrity | Version, run, approval, and restoration relationships pass applicable checks. |
| REL-G10 Quality | Approved NFR targets assessed; unapproved targets are not release criteria. |
| REL-G11 E2E | Mandatory supported lifecycle scenarios assessed with actual results. |
| REL-G12 Defects | No unresolved release-blocking defect; unresolved items have accurate disposition. |
| REL-G13 Runnable delivery | Supported install/startup verified from actual candidate in approved environment. |
| REL-G14 Evidence | Required results are traceable, authentic, sanitized, and reproducible to documented scope. |
| REL-G15 Owner decision | Explicit owner release authorization exists after review. |

Release-blocking outcomes include unauthorized browser side effects, changed-locator execution without required approval, stale/mismatched approval acceptance, permission expansion, unrestricted generated code execution, prohibited sensitive data exposure, incorrect output reported successful, historical definition corruption, unsafe replay of an uncertain operation, missing mandatory safety execution, failed mandatory behavior, failed runnable-release check, or missing required evidence. Risk acceptance cannot waive mandatory safety behavior. No release gate is currently passed by this document.

## 13. Environment, compatibility, and test automation

Use an isolated authorized test browser context, controlled local pages, synthetic fixture data, mock services, temporary approved filesystem root, and reproducible build. Record actual Windows/browser/runtime versions and configuration before interpreting results. Exact supported versions and setup remain subject to DEP-004 and design approval; the presence/version of Python, Node, Chrome, Playwright, Docker, or another tool does not establish compatibility.

Future automation should use only validated test code and bounded fixtures. Do not run unrestricted AI-generated browser code. Unit/contract tools, Playwright, and any CI setup are proposals until approved/available. No dependencies are installed or test commands run as part of this plan. Automate stable deterministic checks first; retain manual review for owner approvals, source semantics, privacy/evidence publication, and release decisions.

## 14. Planning task acceptance checklist

These `TST-AC` items are task-completion criteria from the supplied MNR-005.05 brief, not MANORAX product acceptance tests. Current assessment:

| Group | Current status |
|---|---|
| Governing instructions, repository baseline, upstream artifacts, source authority, actual RTM/risk/MVP state | PASS for inspected current local records; qualifications recorded. |
| Historical experiments, 70 safety cases, requirements/test IDs | PASS for preservation; semantic case-level reconciliation remains pending. |
| Methodology, classifications, statuses, priorities, oracles | DRAFT PREPARED. |
| Functional acceptance and positive/negative test specifications | DRAFT PREPARED; all source-proposed and unapproved. |
| Workflow management gap | PRESERVED; no implicit FR-013. |
| NFR, performance, reliability, security, privacy, usability, accessibility, compatibility | DRAFT PREPARED; thresholds/standards pending. |
| Safety overrides and negative coverage | DRAFT PREPARED; aliases proposed; not executed. |
| Controlled environment, synthetic data, integration/E2E, automation | DRAFT PREPARED; no setup/experiment performed. |
| Test execution records, defects, regression, metrics, release gates | DRAFT PREPARED; product tests not run and no release gates passed. |
| Actual structural/document validation and evidence | Run and report after authoring. |
| Human review | Gate B accepted by owner on 2026-12-16 for this draft within its stated scope. |
| MNR-005.06 handover | Prepared in Section 15. |

This table is a current self-assessment, not a claim that all 50 task acceptance items are formally closed. Owner review may require corrections.

## 15. MNR-005.06 handover

MNR-005.06 may use this draft after human review, preserving its approval status and all limits. Evidence strategy inputs: candidate FR-001–FR-012 and Handbook FR-01–FR-12 remain distinct; NFR-01–07 remain proposed; RTM Gate B is pending; NTV-001–070 remain NOT RUN; EXP ID conflicts remain unresolved; 0/12 prompt-sequence experiments have run; test and benchmark proposals have no actual execution results; test IDs P-AC/P-TC/P-SO are temporary; numeric thresholds and run counts are unapproved; workflow-management and structured extraction mappings remain open; DEP-001–014 remain governed by the dependency register; DEP-007 is blocked; Phase 000/001 gates remain unresolved; formal Phase 002 entry is NO-GO. No MNR-005.06 task is automatically started by this handover.

## 16. Review and approval

**MNR-005.05 disposition:** ACCEPTANCE SPECIFICATION DRAFT PREPARED — OWNER GATE B ACCEPTED WITHIN STATED SCOPE (2026-12-16).  
**Decision record:** [MNR-005.05 Gate B owner decision](../../evidence/002-plan/MNR-005.05/GATE_B_DECISION.md).  
**Formal acceptance baseline:** Not approved.  
**Product tests / benchmarks / security experiments:** NOT RUN.  
**Release readiness:** Not assessed; no gate passed.  
**Formal Phase 002 entry:** NOT MET / NO-GO.  
**GitHub changes / implementation / Git stage, commit, push:** None.

The owner accepted this draft at Gate B with the message “no i am accept this” on 2026-12-16. This acceptance is limited to the acceptance-planning document and its described scope. It does not approve the underlying product requirements/MVP, adopt unverified thresholds, resolve dependencies, establish test execution, authorize product testing/implementation, or progress Phase 002. Gate C (Git staging/commit) and Gate D (publication) remain separate.

