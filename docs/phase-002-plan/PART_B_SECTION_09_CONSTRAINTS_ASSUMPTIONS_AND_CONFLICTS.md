# MANORAX Phase 002 — Plan

## Part B — Product Requirements and MVP Scope

### Section 9 — Constraints, Assumptions, Dependencies, Conflicts, and Scope Reconciliation

**Source:** Owner-supplied Section 9 brief and current repository governance/registers
**Associated work units:** MNR-004 and MNR-005
**Status:** Conditional planning draft; proposed classifications and resolutions require review
**As-of date:** 2026-12-15

> Formal Phase 002 entry remains NOT MET / NO-GO. This section organizes constraints, assumptions, dependencies, and unresolved conflicts for planning. It approves no requirements, resolves no inherited conflict, closes no dependency, freezes no MVP scope, and authorizes no Phase 003 work or implementation.

## 9.1 Purpose and classification

This section distinguishes four planning concepts:

- **Constraint:** a boundary or obligation that limits acceptable product or project choices. Its source and approval state must be explicit.
- **Assumption:** an unverified proposition used to explore a plan. It remains open until suitable evidence confirms, narrows, or rejects it.
- **Dependency:** an external or prior-phase condition tracked in the canonical dependency register. This draft does not change its status.
- **Conflict/reconciliation item:** two or more sources, requirements, or records that do not yet align. Preserve each source and request the proper decision; do not silently choose one.

The attachment’s `ASM-*`, `REC-*`, and constraint labels are not adopted as canonical identifiers. They may be used as temporary references only after checking for collisions and owner approval. The existing `HRC-001–HRC-017` register remains the source of truth for historical conflicts.

## 9.2 Source and evidence baseline

The current workspace revision reviewed for this draft is `f0d3d97eac459e2b571dd4d3343f008c803c0bf7`. The relevant sources inspected were the [dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md), [Phase 002 entry criteria](../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md), [Handbook requirements register](../phase-001-understand/REQUIREMENTS_REGISTER.md), [requirements conflict register](../phase-001-understand/REQUIREMENTS_CONFLICT_REGISTER.md), Part B Sections 3, 5, 7, and 8, and repository governance.

The owner confirmed the exact Handbook V3.0 PDF complete and authoritative on 2026-12-14; its identity and SHA-256 are recorded in [Handbook verification](../phase-001-understand/HANDBOOK_VERIFICATION.md) and the owner decision record. The PDF is external to this repository and was not opened during this task. The requirements register is a repository summary; the Handbook itself describes requirement and architecture content as proposed, with individual project requirements still subject to approval. The repository’s proposed source hierarchy remains pending owner confirmation.

The supplied Section 9 refers to a prior inspection at revision `62234c5bf30e4a6903dfaa76dc8899dbe148c9a0`. This task independently checked the current workspace records; the older revision is not treated as current status evidence. The supplied assertion that all 14 dependencies are open/closed in a specific count is not carried forward; statuses below follow the current canonical register.

## 9.3 Constraint inventory

The following boundaries are planning constraints or source-derived proposals. Their appearance here does not approve product requirements or demonstrate enforcement.

| Area | Boundary to preserve | Current status / evidence limit |
|---|---|---|
| Lifecycle | Keep formal phase gates and handovers intact; conditional planning is not formal Phase 002 entry | Entry criteria currently NO-GO; see Section 9.8 |
| Product scope | Keep the initial candidate centered on local-first, controlled browser automation; P1/P2 remain separately classified | Scope is not frozen; the 23-row and 45-row candidate inventories remain unreconciled |
| Authority | Preserve original source wording, requirement namespaces, owner decisions, and HRC records | Source hierarchy is proposed; requirements and detailed crosswalks remain pending |
| Technical | Treat stack, contracts, module names, runtime budgets, and architecture as proposals until the applicable evidence and approval exist | No architecture or implementation decision is made here |
| Browser/action | Restrict any eventual behavior to explicitly supported, authorized browser contexts and structured operations | Candidate boundary; no application enforcement exists |
| Security | Do not execute unrestricted AI-generated browser code; enforce authorization, least privilege, safe failure, and explicit approval for sensitive changes | Required planning boundary; not verified software behavior |
| Privacy | Exclude credentials, session information, and sensitive values from persisted workflows, logs, and evidence | Required planning boundary; exact filtering and retention rules need review |
| Outcomes | Verify actual results against independent expectations; never infer success from an issued command | Candidate product requirement; implementation and tests are absent |
| Operations | Bound runs, concurrency, retries, timeouts, cancellation, and interruption recovery | Exact numeric limits and semantics are unresolved |
| Quality | Address keyboard access, visible focus, understandable status, reproducible installation, traceability, and maintainability | NFRs remain proposed; audits/benchmarks are not evidenced here |
| Resources | Plan for a solo owner with finite time and capacity; avoid unsupported delivery dates or effort estimates | Capacity evidence and realistic estimates are not established |
| Distribution/identity | Preserve provisional MANORAX identity and scoped MIT owner intent accurately | No legal clearance; third-party rights and public release remain separate |

Competition-specific eligibility, dates, rubric, and deliverable constraints remain subject to DEP-003 verification. Do not derive a project schedule or release promise from the supplied planning text.

## 9.4 Assumptions requiring evidence

The owner-supplied brief proposes 20 assumptions and `ASM-001–ASM-020`. This draft does not establish those IDs as canonical. The subjects below consolidate them into review groups without implying that evidence exists:

| Assumption group | Examples requiring validation | Appropriate evidence direction |
|---|---|---|
| Founder problem and product value | A genuine recurring browser task exists; the problem is costly enough; controlled self-healing is useful | Owner-supplied problem account and, if separately authorized, consented user research |
| Recorder and workflow generation | Supported browser actions can be captured and converted to valid reusable workflows | Approved feasibility experiments with expected events and valid/invalid workflow evidence |
| Deterministic execution and repair | Replay is sufficiently predictable; failures can be classified; alternatives can be ranked safely; ambiguity can be blocked | Controlled experiments covering normal, failure, ambiguous, and prohibited paths |
| Outcomes and approval | Independent assertions can reject incorrect outputs; users understand proposal-specific repair approval | Positive/negative artifact checks and authorized, consented review evidence |
| Environment and packaging | Python 3.14.7 and the rest of the proposed stack can support the actual scope; local packaging is feasible | Compatibility review, approved environment setup, reproducible clean-environment evidence |
| Data, concurrency, and capacity | SQLite/local storage and one active run are adequate; mandatory scope fits available capacity | Workload/resource assessment and evidence-based backlog decomposition |
| Optional AI | AI adds sufficient value to justify its privacy, cost, and operational impact | Separate opt-in comparison against deterministic behavior; core remains independent |
| Security model | Proposed boundaries are sufficient for the controlled MVP threat model | Threat model and executed security-negative scenarios |

An isolated smoke check cannot validate an end-to-end product assumption. In particular, environment/package smoke evidence does not satisfy P-EXP-001–012 or the product safety criteria unless mapped and accepted under the canonical experiment and entry records.

## 9.5 Inherited dependency status

The following statuses are transcribed from the current [Dependency Register](../phase-001-understand/DEPENDENCY_REGISTER.md), not reconstructed from the supplied attachment. This section makes no status changes.

| ID | Current register status | Planning impact |
|---|---|---|
| DEP-001 | RESOLVED for source identity/authority; residual requirement conflicts tracked separately | Use confirmed source identity; preserve DEP-011/HRC conflicts |
| DEP-002 | OPEN | Formal Phase 000 acceptance and phase progression remain blocked |
| DEP-003 | OPEN; conditional candidate-source baseline prepared | Applicable competition edition/rules remain unverified |
| DEP-004 | IN_PROGRESS | Python 3.14.7 is a candidate; persistent environment and compatibility/readiness work remain incomplete |
| DEP-005 | PARTIALLY_VERIFIED | Live/local Git evidence has limits; account identity/settings and history reconciliation remain outstanding |
| DEP-006 | OWNER_VERIFICATION_REQUIRED | Actual ChatGPT Project settings and shared-source access lack evidence |
| DEP-007 | BLOCKED | No authenticated GitHub Projects access or authorized live change evidence |
| DEP-008 | OPEN | Name remains provisional; namespace/domain/trademark/store/commercial clearance is unresolved |
| DEP-009 | OWNER_APPROVED — scoped | MIT intent covers original owner-authored software contributions; third-party rights/publication are separate |
| DEP-010 | OPEN | Original-art rights/distribution and accessibility contrast work remain unresolved |
| DEP-011 | PARTIALLY_VERIFIED | Proposed hierarchy and handbook-dependent content are not fully reconciled |
| DEP-012 | OPEN | Historical prompt/session/model/effort provenance gaps remain |
| DEP-013 | OWNER-APPROVED administrative crosswalk | Parent MNR labels and topic-level mapping are approved; individual historical task-title conflicts remain |
| DEP-014 | OPEN — founder input pending | Genuine founder problem/workflow evidence is absent |

## 9.6 Existing conflict preservation

All 17 entries in the canonical [Requirements Conflict Register](../phase-001-understand/REQUIREMENTS_CONFLICT_REGISTER.md) remain open. This draft does not rewrite or close them.

| Conflict IDs | Subject summary |
|---|---|
| HRC-001 | Successive MNR-001 task-label and mapping differences |
| HRC-002 | Handbook authority language versus proposed content and baseline treatment |
| HRC-003 | Unverified competition identity, edition, dates, eligibility, and rules |
| HRC-004 | Proposed technology/architecture/contracts versus approval status |
| HRC-005 | Handbook brand statements versus provisional identity and unresolved clearance |
| HRC-006 | Proposed schedule versus actual lifecycle entry gates |
| HRC-007 | Handbook repository layout versus current repository conventions |
| HRC-008–HRC-010 | MNR-002 task-title, sequence, and evidence-mapping differences |
| HRC-011 and HRC-015 | Colliding experiment ID sequences |
| HRC-012 | Recorder and generator event/schema contract differences |
| HRC-013 | Generator schema versus executor action inventory |
| HRC-014 | Executor result, failure, and artifact provenance contract gaps |
| HRC-016–HRC-017 | MNR-003 feasibility, handover, recommendation, and review sequence differences |

Use the conflict register’s proposed treatments as resolution work only where applicable; do not infer that the proposed treatments have been approved or executed. Keep prior task labels, experiment records, source IDs, and evidence provenance intact.

## 9.7 Requirement namespace and scope reconciliation

The owner-supplied FR-001–FR-012 and Handbook-derived FR-01–FR-12 namespaces are distinct. The current Part B drafts provide only provisional semantic relationships; they do not settle equivalence, coverage, or source priority. NFR-01–NFR-07 remain source-derived proposed requirements, not accepted quality commitments.

The Section 9 attachment’s REC-001–REC-012 labels are proposed working references, not canonical conflict IDs. Their subjects are:

| Proposed subject | Issue to resolve before the relevant approval gate |
|---|---|
| Workflow editing and management | Ensure required listing, inspection, supported editing, validation, version creation, and history integrity are covered |
| Workflow archival | Define archival, historical retention, and execution eligibility semantics |
| Basic workflow import | Reconcile source-required valid import and rejection of invalid/unsupported input with candidate scope |
| Structured data extraction | Decide how authorized page extraction and schema/row validation are covered; CSV output verification alone is not equivalent |
| Advanced editor | Preserve the optional classification question; do not silently move into P0 |
| Artifact/diagnostic coverage | Define supported artifact types, provenance, sanitization, and truthful run binding |
| Supported action inventory | Reconcile event generation, schema, executor allowlist, permissions, and error behavior |
| Outcome assertion inventory | Define permitted assertion types and actual evidence needed to reject incorrect results |
| Repair eligibility/ranking/ambiguity | Define eligible failures, candidate evidence, calibration, ambiguity handling, and fail-closed outcomes |
| Approval validity/reuse | Define proposal/context binding, staleness, duplication, revocation, expiry, and side-effect order |
| Runtime limits/benchmarks | Establish justified resource/time/retry targets; uncalibrated source values are not commitments |
| Runnable release/cloud deployment | Clarify local runnable demonstration versus hosting/deployment obligations after competition verification |

These subjects may overlap existing HRC entries and other decision records. Do not create twelve new canonical HRCs or make the recommendations in the source attachment binding without review.

## 9.8 Formal Phase 002 readiness and evidence boundary

The current [Phase 002 entry criteria](../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md) records P2E-001–P2E-009 and P2E-015 as NOT MET, P2E-010–P2E-012 as PARTIAL, P2E-013 satisfied for audit only, and P2E-014 satisfied for local documentation validation while Gate B remains pending. The recorded formal decision is NO-GO / NOT AUTHORIZED.

The same register records P-EXP-001–012 as not run, 0/70 safety cases executed, technical feasibility undetermined/inconclusive, no approved requirements or MVP scope, critical findings unresolved, and owner progression authorization absent. Do not replace those formal records with isolated tool smoke checks or this draft. Reconfirm status only by updating the canonical record from new, genuine evidence.

## 9.9 Change-control and decision record proposal

Any future requirement or scope change should be presented with:

1. Exact source and current approved/proposed wording, with stable IDs preserved.
2. Requested delta and reason; distinguish correction, clarification, scope change, and source conflict.
3. Impact on user needs, FR/NFR, P0/P1/P2, stories/use cases, architecture, security/privacy, dependencies, acceptance evidence, and estimates.
4. Alternatives and consequences, including maintaining the current proposal pending evidence.
5. Required owner/authority review and explicit approval status.
6. Updates to affected canonical registers and traceability only after approval; preserve prior versions and conflict history.
7. Validation evidence and limitations, with implementation/test status recorded separately from approval.

This is a proposed governance outline, not an adopted change-control policy. Follow existing governance and source register until the owner approves any policy change.

## 9.10 Inputs to Section 10 and open decisions

Section 10 may assess a **proposed** MVP baseline and freeze readiness using the current evidence. It must not call the baseline approved or frozen unless all required conflicts, scope decisions, evidence, approvals, and lifecycle gates are actually resolved. A readiness assessment may properly conclude NOT READY / NO-GO.

Outstanding decision subjects include: requirements namespace crosswalk; workflow management/editing, archive, and import behavior; structured extraction scope; advanced editor classification; supported actions/assertions; repair and approval contracts; runtime limits; runnable release expectations; final compatible environment; competition requirements; unresolved source/identity records; founder problem evidence; and formal phase progression. Existing owner decisions remain scoped as recorded; this list does not reopen decisions already made or enlarge their scope.

## 9.11 Limitations and status

The 1,548-line supplied Section 9 brief includes its own Section 10 preview and exported interactive/rendering text. This draft addresses Section 9 only, omits rendering artifacts, and corrects stale source/dependency statements against the current repository records. No application research, installation, experiment, product/security test, dependency closure, conflict resolution, requirement approval, or external operation occurred.

**Section 9: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** The constraint groupings and change-control outline are proposals. The canonical dependency, conflict, and entry registers remain authoritative for their recorded statuses. Formal Phase 002 entry, requirements approval, MVP freeze, implementation, and Phase 003 progression remain unauthorized.
