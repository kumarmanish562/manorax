# MANORAX Phase 002 — Plan
## Part B — Product Requirements and MVP Scope
### Section 4 — Nonfunctional Requirements Specification (NFR-01–NFR-07)

**Source scheme:** Handbook-derived NFR-01–NFR-07, preserved from the repository requirements register
**Associated work unit:** MNR-004
**Proposed organizational task:** MNR-004.04 — Nonfunctional Requirements
**Status:** Conditional planning draft; not an approved quality baseline
**As-of date:** 2026-12-15

> Formal Phase 002 entry remains NOT MET / NO-GO. The owner confirmed the exact Handbook V3.0 PDF complete and authoritative on 2026-12-14; the register records 21 pages and text inspection, with visual rendering not performed. The source describes requirements/architecture as proposed. The seven IDs below are preserved, but project approval of individual NFRs and all subordinate clauses/targets remains pending. No implementation or verification is claimed.

## 4.1 Purpose and specification conventions

Functional requirements state what MANORAX should do. Nonfunctional requirements (NFRs) state quality characteristics and operational constraints under which the proposed behavior would be acceptable. This section organizes the broader quality topics under the existing seven Handbook-derived parent IDs; it does not create a competing NFR-001–NFR-012 scheme.

Statements below are proposed refinements for eventual SRS review. “Shall” within a candidate statement does not mean that the statement is owner-approved. Subordinate labels such as `NFR-01.01` and acceptance labels such as `AC-NFR01-01` in the supplied material are administrative proposals; they are not established source IDs and are not adopted as canonical IDs here.

## 4.2 Preserved source requirements

| ID (preserved) | Repository register summary | Candidate quality area | Actual project state |
|---|---|---|---|
| NFR-01 | Local-first operation; restricted networking; offline demonstration with local fixtures. | Local-first operation, network boundaries, AI independence. | Proposed; NOT_IMPLEMENTED; NOT_RUN; owner review pending. |
| NFR-02 | Bounded execution/resources/retries; one active run; timeout, cancellation, restart checks. | Reliability, performance, boundedness, recoverability. | Proposed; NOT_IMPLEMENTED; NOT_RUN; owner review pending. |
| NFR-03 | Keyboard access, visible focus, readable contrast, understandable status. | Usability and accessibility. | Proposed; NOT_IMPLEMENTED; NOT_RUN; owner review pending. |
| NFR-04 | Reproducible installation, pinned dependencies, clean-environment release test. | Compatibility and reproducibility. | Proposed; NOT_IMPLEMENTED; NOT_RUN; owner review pending. |
| NFR-05 | No plaintext secrets, unrestricted code execution, or unauthorized browsing. | Security and privacy. | Proposed; NOT_IMPLEMENTED; NOT_RUN; owner review pending. |
| NFR-06 | Traceable runs, versions, approvals, audit events, and consistent persistence. | Auditability, integrity, provenance. | Proposed; NOT_IMPLEMENTED; NOT_RUN; owner review pending. |
| NFR-07 | Maintainable interfaces, typed schemas, focused modules, regression coverage. | Maintainability and engineering quality. | Proposed; NOT_IMPLEMENTED; NOT_RUN; owner review pending. |

Use the [canonical requirements register](../phase-001-understand/REQUIREMENTS_REGISTER.md) for source wording and [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md) for current dependency states. Do not silently expand, narrow, or renumber the source requirements.

## 4.3 Requirement relationships and NFR specification fields

Each NFR qualifies one or more functional requirements. For example, FR-003 describes supported workflow execution; NFR-01 may constrain local/network operation, NFR-02 bounds time/resources, NFR-03 governs usable status, NFR-04 constrains supported runtime, NFR-05 constrains permissions/privacy, NFR-06 preserves traceability, and NFR-07 supports maintainable/testable behavior. This is a conceptual relationship, not a claim that all seven NFRs are approved or a chosen architecture.

An eventual SRS entry should record: parent ID; exact source; title; candidate statement; objective/rationale; scope; quality clauses; measurement and conditions; target and its approval status; verification method/environment; pass/fail conditions; related FRs; dependencies; evidence; and actual review/approval state. Preserve unknown values instead of filling them with guesses.

## 4.4 NFR-01 — Local-first operation

**Candidate statement:** Mandatory workflow management and deterministic execution should remain operable without a hosted MANORAX service or external AI dependency. Network access and external transfers should be limited to authorized target-site interactions and separately approved/opted-in integrations. Required workflow and run information should remain under the intended local control boundary.

**Candidate acceptance examples:**

- With optional AI credentials/service unavailable, mandatory deterministic functions remain available.
- After required installation, a controlled local fixture can run its applicable workflow checks with external network access disabled.
- An optional transfer without applicable opt-in is prevented.
- An unavailable target website is reported as an external dependency failure, not a local platform success.

**Boundary:** Local-first does not mean every task or target website works offline. Installation, approved updates, and an external target may need connectivity. Network architecture and storage implementation remain future design decisions.

## 4.5 NFR-02 — Reliability, performance, and bounded execution

**Candidate statement:** Supported execution and recovery should be bounded by defined time, resource, concurrency, and retry limits. Cancellation, interruption, restart, and failure should produce truthful states, prevent unintended further actions, release applicable resources, and never convert incomplete work into verified success.

Candidate quality topics include timeouts for steps and whole runs, bounded recovery attempts, the proposed initial single-active-run limit, resource cleanup, failure isolation, state integrity, and restart/recovery behavior. Exact limits require feasibility evidence, risk review, and owner approval.

### Supplied performance-budget candidates (not accepted targets)

| Operation | Supplied candidate | State and missing basis |
|---|---:|---|
| Workflow validation | p95 ≤ 1 second for up to 50 steps | Proposed; fixture/hardware and measurement method need approval. |
| Candidate discovery | p95 ≤ 2 seconds on defined local fixtures | Proposed; candidate set and fixture not established. |
| Local metadata retrieval | p95 ≤ 500 ms | Proposed; workload and environment not established. |
| Monitoring update | p95 ≤ 1 second | Proposed; user/performance need not validated. |
| Standard supported action timeout | 10 seconds | Proposed; action types and timeout semantics need definition. |
| Navigation timeout | 30 seconds | Proposed; page/load conditions need definition. |
| Download timeout | 60 seconds | Proposed; download conditions need definition. |
| Active run budget | 180 seconds | Proposed; workflow bounds and failure policy need definition. |
| Cancellation cleanup | Within 5 seconds | Proposed; observable cleanup condition and supported environment need definition. |
| Workflow/artifact size, browser/backend memory, approval expiry, retention | Not set | Must be justified and reviewed before baseline approval. |

These values are retained because they were supplied as planning candidates, not because they are known feasible or appropriate. They must not be treated as owner commitments, implemented configuration, or pass results. Security and correctness take precedence over speed.

### Measurement approach

Any future benchmark should record the actual operating system/build, CPU, memory, storage, Python/Node/browser/Playwright and dependency versions, fixture, workflow size, browser mode, network conditions, and genuine Git revision/working-tree state. Define objective, start/end boundaries, warm-up, trial count, handling of failed/timed-out attempts, statistics, target comparison, and limitations. Synthetic calculator values in the attachment are examples only. A small sample cannot establish a robust tail-latency target; sample size must match the decision being made.

Future quality measures may include outcome-verified execution success, approved repair effectiveness, failure-classification accuracy, verification false-acceptance rate, cancellation behavior, and recovery correctness. Define eligible denominators and preserve failed attempts. A proposed 0% false acceptance applies, at most, to a specifically defined controlled negative test set; it cannot establish universal correctness.

## 4.6 NFR-03 — Usability and accessibility

**Candidate statement:** Critical workflow creation/management, execution, repair review, outcome inspection, approval/rejection, and restoration interactions should be understandable and accessible. Keyboard operation, visible focus, meaningful control names, distinguishable states, non-color-only communication, and clear error/repair explanations should be considered and verified.

The user should be able to distinguish pending approval, running, failed, cancelled, completed, and outcome-verified states. Repair review should explain the failure, proposed change, affected workflow/version, limitations, and what approval would authorize. This is a requirements-level expectation, not a UI design.

### Supplied accessibility candidates

The attachment proposes a WCAG 2.2 AA-oriented review with contrast candidates of at least 4.5:1 for normal text, 3:1 for large text, and 3:1 for applicable non-text controls, plus keyboard access for all defined critical interactions, visible focus, no critical color-only status, no unlabeled critical controls, and no critical keyboard traps. Treat the standard/version, applicability, thresholds, and evaluation scope as proposals requiring review before any conformance claim.

The repository records seven historical brand-color contrast failures under DEP-010. These are relevant evidence about the tested brand combinations only; they do not establish application-wide accessibility. Do not claim a contrast evaluator validates rendered controls, focus, accessible names, or full conformance.

Usability evaluation may later assess task completion, workflow-creation effort, error recovery, repair comprehension, approval clarity, outcome understanding, keyboard interaction, and consented user feedback. No participant findings or numerical usability target are claimed here.

## 4.7 NFR-04 — Compatibility and reproducibility

**Candidate statement:** The project should document the actual supported development and execution environment, use reproducible dependency resolution appropriate to approved architecture, and provide a clean-environment verification procedure for a runnable release. Missing or incompatible prerequisites should produce understandable diagnostics.

Current environment context: Windows is the intended development OS; Python 3.14.7 is an owner-selected **candidate** subject to compatibility validation; persistent environment readiness remains DEP-004 IN_PROGRESS. The proposed React/TypeScript/Vite, Chrome-compatible recorder, Playwright, SQLite, Docker, and CI entries remain proposals, not approval, installation, support guarantees, or architecture decisions. No Firefox/Safari/Linux/macOS or cloud support promise is established by this section.

Future acceptance evidence should record exact runtime/dependency versions and clean-environment steps; demonstrate the supported install/build/launch and controlled workflow; verify required browser/runtime behavior; and show useful failure messages when prerequisites are absent. Current historical isolated smoke results are limited setup evidence, not complete product compatibility or release verification.

## 4.8 NFR-05 — Security and privacy

**Candidate statement:** The system should protect user data, workflow definitions, browser sessions, operations, and local artifacts from unauthorized access or behavior. It should enforce least-privilege authorization and validated structured operations, reject unrestricted executable instructions and unauthorized browsing, protect secrets before persistence/logging/evidence, and require genuine approval before changed-locator execution. Safeguards should not be bypassed by UI state, repair confidence, or optional AI suggestions.

Candidate review areas include sensitive-field filtering before persistence; origin/action/session boundaries; valid workflow input; file access; local API access; redirects/navigation; permission revocation; sanitized diagnostics; secure handling of approval and artifact metadata; and defense against optional AI instructions that attempt to override controls. Exact threat model, permission model, secret policy, storage handling, and enforcement design are not established here.

Acceptance planning should include negative cases for unauthorized origin/action, invalid workflow content, missing/stale/replayed approval, unauthorized tab capture, sensitive-value persistence, file/API access, redirects, permission revocation, and AI prompt attempts to override restrictions. A written list does not prove the control works; actual security tests remain NOT_RUN.

## 4.9 NFR-06 — Auditability, traceability, and data integrity

**Candidate statement:** Relevant workflow versions, run/step outcomes, repair proposals, human decisions, verification results, and permitted artifacts should be consistently associated and retrievable for authorized review. Records should distinguish actual observations from planned actions and should not expose prohibited sensitive information.

Candidate verification topics include correct run-to-version association; executed versus unexecuted steps; repair proposal-to-run/step links; preserved approval/rejection; expected versus observed results; immutable prior versions; rollback relationships; consistency checks; and retention/cleanup policy. Record retention periods and exact audit event design remain unresolved. This requirement does not choose a database or schema.

Candidate measures can include completeness among eligible controlled records, invalid relationship counts in integrity tests, unsupported success claims, and prohibited secret exposure. Denominators and test conditions must be defined. A zero-run sample proves nothing about completeness.

## 4.10 NFR-07 — Maintainability and engineering quality

**Candidate statement:** The system should use focused, understandable, testable responsibilities, explicit interfaces, validated data contracts, and traceable engineering decisions, favoring the simplest maintainable solution that satisfies approved requirements.

Candidate review areas include component responsibility clarity; explicit contracts; validation at boundaries; consistent shared data definitions; independent testability of mandatory deterministic behavior; automated negative tests for critical safeguards; regression checks; documented and approved material decisions; justified dependencies; traceable defect correction; and avoiding duplicate implementation/documentation. These do not approve a specific module split, type system, framework, or architecture.

Potential quality targets—required tests/build/type/schema checks pass, no unresolved blocking lint findings, critical defects resolved before release, decisions traceable, and no mandatory AI coupling—must be tied to the eventual approved quality plan. Do not set a code-coverage percentage before modules and risk-based tests are defined; line coverage alone does not establish safety or correctness.

## 4.11 Quality coverage and functional traceability

The seven parent NFRs provide a place to analyze broader quality attributes without creating extra parent identifiers:

| Quality attribute | Primary NFR | Supporting relationship (proposed) |
|---|---|---|
| Local-first and external AI independence | NFR-01 | NFR-05, NFR-07 |
| Reliability, boundedness, performance, recovery | NFR-02 | NFR-06, NFR-07 |
| Usability and accessibility | NFR-03 | NFR-05, NFR-06 |
| Compatibility and reproducibility | NFR-04 | NFR-02, NFR-07 |
| Security and privacy | NFR-05 | NFR-01, NFR-06 |
| Auditability and data integrity | NFR-06 | NFR-02, NFR-05 |
| Maintainability and testability | NFR-07 | NFR-02, NFR-04, NFR-06 |

All relationships are provisional and many-to-many. Relevant NFRs should be linked to FR-001–FR-012, while keeping the FR semantic crosswalk and open workflow-management/data-extraction gaps visible. A dash or missing matrix cell must not waive system-wide security or privacy rules.

## 4.12 Proposed NFR acceptance inventory and validation

The supplied section proposes 78 acceptance scenarios across seven parent NFRs. This count is an inventory claim from the attachment, not an executed result or approved test catalog. Review individual scenario definitions and deduplicate overlapping FR/security checks before establishing canonical IDs. All proposed NFR acceptance scenarios remain NOT_RUN.

Documentation-level review may check source preservation, measurable methods, consistency, traceability, approval state, and whether proposed targets are labeled correctly. Product-level verification later requires actual implementation, an approved environment/fixture, execution, results, and recorded evidence. These validation types must not be conflated.

## 4.13 Outstanding NFR decisions

- Adoption or revision of proposed subordinate clauses and acceptance IDs.
- Final performance/timeout/resource/retry/concurrency limits and their evidence basis.
- Benchmark fixture, environment, sample size, measurement boundaries, and failure accounting.
- Accessibility standard/version, evaluation scope, and relationship to existing brand contrast findings.
- Supported OS/browser/runtime matrix and compatibility evidence; DEP-004 remains IN_PROGRESS.
- Security/privacy threat model, sensitive data policy, permission enforcement, and retention rules.
- Audit-event completeness, integrity, and record lifecycle.
- Maintainability checks, test scope, and release quality gates.
- Crosswalk to requirements and resolution of the FR-11 structured-data-extraction gap.

Use the canonical decision, conflict, risk, dependency, and evidence records. Do not create a new dependency ID for each unresolved NFR issue.

## 4.14 Section assessment

| Area | Status |
|---|---|
| Seven source-derived NFR identifiers preserved | Yes; source register retained |
| Candidate quality statements and verification examples | Drafted; not approved |
| Performance budgets and accessibility thresholds | Supplied proposals only; unapproved and unvalidated |
| Functional-to-NFR mapping | Proposed; needs review and traceability integration |
| Security, privacy, and audit requirements | Draft candidates; not implemented or tested |
| Compatibility | Python 3.14.7 remains a candidate; DEP-004 IN_PROGRESS |
| NFR acceptance scenarios | 78 proposed by source; NOT_RUN, not adopted as canonical test IDs |
| Formal NFR/baseline approval | Pending / not authorized |
| Formal Phase 002 entry | NOT MET / NO-GO |

**Part B, Section 4 status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** This section performs no benchmarks, accessibility audit, security tests, application tests, dependency closure, or phase progression.
