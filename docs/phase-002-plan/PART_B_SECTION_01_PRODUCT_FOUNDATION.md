# MANORAX Phase 002 — Plan
## Part B — Product Requirements and MVP Scope
### Section 1 — Product Vision, Mission, Problem Definition, and Value Proposition

**Associated source work unit:** MNR-004
**Proposed organizational task:** MNR-004.01 — PRD
**Intended target artifact:** `PRD.md` (this section is input, not the complete PRD)
**Status:** Conditional planning draft; product specification proposed, not approved
**As-of date:** 2026-12-14

> Formal Phase 002 entry remains NOT MET / NO-GO. This section preserves intended product direction but does not validate demand, confirm the founder's problem, approve requirements or MVP scope, establish commercial name clearance, or authorize implementation.

## B.1.1 Product identity and positioning status

| Attribute | Current project record |
|---|---|
| Provisional project/product name | MANORAX (display name Manorax) |
| Full title | Manorax — Intelligent Self-Healing Automation Platform |
| Tagline | Automate once. Evolve forever. |
| Philosophy | Record. Execute. Heal. Evolve. |
| Intended category | Local-first browser workflow automation with bounded repair proposals |
| Commercial name status | Provisional under ADR-0001; DEP-008/DEP-010 remain open |

The attachment includes an expansion of the name into founder/brand meanings. No verified provenance for that wordplay is recorded here, so it is not treated as an approved brand etymology or product fact. The official project identity remains governed by ADR-0001 and owner decisions.

## B.1.2 Proposed product definition

**Short definition:** MANORAX is an intended local-first browser automation platform that can convert supported demonstrations into reusable structured workflows, execute them deterministically, detect supported failures, propose bounded repairs subject to human approval, and verify actual task outcomes.

The intended lifecycle includes recording, workflow generation and management, execution, failure diagnosis, candidate discovery, repair review, human approval, bounded retry, outcome verification, and version management. These capabilities are planned. This draft does not claim they exist in working software.

Optional AI assistance may be considered for approved optional capabilities, but the mandatory deterministic core must not depend on an external AI service or execute unrestricted generated browser code. Permissions, validation, and user approval must remain independently enforced.

## B.1.3 Proposed vision and mission

**Proposed vision:** Create reliable, adaptable, user-controlled browser automation that lets people reuse supported workflows and manage changes safely.

**Proposed mission:** Simplify repetitive browser automation through supported demonstration capture, validated workflow creation, deterministic execution, explainable recovery proposals, human control, and actual outcome verification.

These statements are product-planning proposals, not evidence of user need or owner-approved requirements. The vision is the intended long-term direction; the mission describes intended product responsibilities; objectives and requirements must make those responsibilities testable.

## B.1.4 Problem definition and evidence state

### Problem hypotheses

The supplied material identifies plausible issues in repetitive browser work: repeated manual effort, complexity creating automation, failures after interface changes, maintenance overhead, unclear diagnostics, unsafe recovery, uncertain task outcomes, weak workflow history, privacy concerns, and limited execution visibility. These are **hypotheses to investigate**, not completed research findings.

**Provisional problem statement:** Users performing recurring browser-based tasks may face repeated effort and automation maintenance when supported website interfaces change; failed workflows can require manual correction or leave task outcomes uncertain. MANORAX intends to investigate whether structured recording, deterministic execution, bounded recovery proposals, and actual outcome checks can reduce that burden while preserving user control and safety.

**Technical challenge:** Determine how supported browser interactions can be captured, represented as validated workflows, executed predictably, and recovered from only when failures and alternatives meet defined conditions—without unrestricted code execution, unauthorized actions, or unverified success claims.

**Illustrative user statement:** “I want reusable automation for recurring browser tasks, and I want to understand and control any proposed recovery when a supported change causes a failure.” This is a drafted hypothesis, not a participant quotation.

### Current evidence limits

| Evidence area | Current status to preserve |
|---|---|
| Genuine founder problem and task | Not established; DEP-014 remains OPEN and input pending. |
| Personal task frequency/duration and manual baseline | Not measured/confirmed. |
| Participant research and target-user demand | No completed evidence established; unvalidated. |
| Competitor trials and differentiation | Not established/validated. |
| Market opportunity hypotheses | Prior assessment: 0 of 9 validated. |
| Mapped feasibility experiments | P-EXP-001–012 NOT RUN. |
| Safety cases | 0/70 executed; no safety conclusion. |
| Isolated environment smoke checks | Successful historical checks provide limited setup evidence only; they do not establish product-level feasibility. |

The W-01 report-download workflow and locator-change scenario are synthetic technical demonstration candidates, not the founder's confirmed recurring task or actual MANORAX results. Any locators, CSV examples, and expected outputs in the supplied material remain illustrative.

## B.1.5 Root-cause and opportunity hypotheses

Potential causes to investigate include changing page structure, unstable selectors, limited failure diagnostics, missing independent outcome checks, inadequate recovery controls, and weak version history. Proposed product directions map these hypotheses to supported capture, structured workflows, diagnostics, bounded candidate discovery, human approval, outcome verification, and rollback. Neither the causal analysis nor the proposed solutions are validated by this draft.

The supplied OPP-01–OPP-09 labels and hypotheses are administrative proposals. They should be reconciled with the existing nine Phase 001 market hypotheses rather than replacing them. Each needs the stated research, experiment, or usability evidence before being presented as a finding or competitive distinction.

## B.1.6 Proposed value proposition

**Proposed value proposition:** Help users create reusable browser workflows from supported demonstrations, execute them predictably, recover from eligible failures through explained human-approved proposals, and verify actual outcomes—while keeping core operation local-first and independent of optional AI.

Potential value dimensions include reduced workflow recreation, clearer diagnostics, controlled maintenance, fewer false success claims, user control, and recoverable workflow history. These are intended benefits, not measured outcomes. Whether the combination is useful, differentiated, or valuable to a target group remains an open research question.

## B.1.7 Product principles and user-control boundary

1. **Record:** Capture only supported interactions in authorized sessions and protect sensitive values.
2. **Execute:** Run validated structured workflows through supported deterministic operations.
3. **Heal:** Detect only supported failures; propose bounded, explainable alternatives; abstain when eligibility is uncertain.
4. **Evolve:** Preserve approved workflow changes and history; do not autonomously modify application code or self-learn without control.
5. **Verify throughout:** Check actual expected outcomes, not just action completion.

The user defines task intent, authorizes scope, reviews proposals, decides whether to approve changed behavior, and manages workflows. The system may capture, validate, execute permitted actions, diagnose, propose, and verify within approved constraints. Discovery or AI suggestions must never grant themselves permission.

## B.1.8 Strategic objectives and traceability candidates

The supplied PO-001–PO-012 objective labels are proposed administrative IDs. The following candidate links retain the supplied FR-001–FR-012 scheme but do not resolve its conflict with Handbook FR-01–FR-12:

| Product objective candidate | Supplied FR reference | Qualification |
|---|---|---|
| Capture supported browser interactions accurately | FR-001 | Candidate relationship only. |
| Generate reusable structured workflows | FR-002 | Candidate relationship only. |
| Enable workflow editing and management | FR-002, FR-009 | Coverage explicitly unresolved. |
| Execute supported workflows predictably | FR-003 | Candidate relationship only. |
| Provide step-level execution visibility | FR-011 | Candidate relationship only. |
| Identify supported failures and discover eligible alternatives | FR-004, FR-005 | Candidate relationship only. |
| Present explainable repair proposals | FR-006 | Candidate relationship only. |
| Enforce human approval | FR-008 | Candidate relationship only. |
| Verify actual outcomes | FR-007 | Candidate relationship only. |
| Preserve history and recoverability | FR-009, FR-010 | Candidate relationship only. |
| Enforce permissions and operational boundaries | FR-012 | Candidate relationship only. |

Do not treat this table as a crosswalk, approved objective set, or replacement for preserved source requirements. See the Phase 002 Section 2 requirements-identity discussion and the canonical requirements register.

## B.1.9 Product metrics and calculator limits

Potential future measures include recording accuracy, workflow validity, outcome-verified execution success, failure classification, eligible repair outcomes, verification accuracy, approval/permission enforcement, rollback correctness, workflow creation time, full task duration, maintenance effort, user understanding, satisfaction, and comparable productivity impact. Metric definitions must include conditions, denominator, sample size, measurement method, and justified target before results can be interpreted.

The supplied value-calculator outputs (6.00 hours, 3.08 hours, 2.92 hours saved, 48.6%, 3.67 hours subsequent savings, and nine-execution break-even) lack visible verified input values. They are excluded as project estimates. Actual productivity evaluation must include setup, review, unsuccessful runs, recovery, and maintenance—not just successful browser execution.

## B.1.10 Scope, non-goals, assumptions, and constraints

The supplied Phase B proposal uses 12 P0, 6 P1, and 5 P2 capability labels. The repository has a separate 45-row MNR-003.10 candidate inventory. Those inventories are unreconciled; this section preserves the concept and does not approve the supplied counts or classifications. Sections B.5–B.7 are intended to examine scope separately.

Candidate non-goals/constraints for review include: no general-purpose autonomous web agent; no unrestricted browser code; no claims of universal site support or guaranteed recovery; no CAPTCHA circumvention or unauthorized credential collection; no unapproved actions, unlimited retries, or silent changed-locator execution; no required external AI for mandatory core operation; and no desktop/mobile/cloud/collaboration/marketplace scope in the candidate initial release. These statements must be reconciled with authoritative requirements before approval.

Assumptions needing evidence include existence of a meaningful recurring founder task, reliable supported capture, valid workflow generation, feasible deterministic execution, discoverable eligible alternatives, useful repair explanations, independently defined outcomes, persistence feasibility, manageable solo scope, user value of local-first operation, AI independence, and competition applicability. The supplied PA-001–PA-012 IDs are proposals; integrate with the existing assumptions register instead of duplicating it.

Constraints include the current conditional-planning-only authorization, open Phase 000/001 gates, incomplete environment readiness, unresolved competition rules, safety/privacy requirements, source conflicts, and unknown owner capacity. No final stack version, architecture, performance target, or implementation schedule is approved here.

## B.1.11 Product validation plan and founder input

The supplied claim-to-evidence mapping is retained as a proposal: investigate actual repetitive work through founder/participant evidence; evaluate recording through controlled task creation; reuse through repeated executions; failure detection and candidate discovery through controlled experiments; approval and permissions through negative tests; verification through positive and negative outputs; versioning through history/rollback checks; value through comparable manual/automated trials; usability through consented evaluation; and local-first operation through actual design/release evidence.

DEP-014 remains open. Any founder account should be genuine and may be partial; it should capture an actual task, purpose, frequency, duration (if known), steps, difficulty, workaround, failures, expected outcome, and motivation. Do not include passwords, tokens, confidential business information, or private browser/session data. Supplying a narrative alone does not establish measured productivity, broader demand, feasibility, or safety.

## B.1.12 Owner-supplied competition framework

The owner-supplied weights are Lifecycle Coverage and Depth (30), Codex Capability Use and Fit (25), Model and Reasoning-Effort Discipline (20), Working Result and Engineering Craft (15), and Problem Worth Solving and Originality (10). Their applicability remains unverified under DEP-003. This section claims no competition marks or compliance.

## B.1.13 Proposed product charter for PRD integration

The proposed charter is: MANORAX is intended to help users create reusable browser workflows from supported demonstrations, run them deterministically, recover from eligible failures through bounded proposals with genuine human approval, verify outcomes, and preserve workflow history. Its direction is local-first and deterministic-first. Problem relevance, user demand, feasibility, supported repair performance, safety, and measurable benefit remain unverified. The name is provisional. All source conflicts and dependencies remain open according to their canonical records.

This charter is an input for the eventual `PRD.md`, not the complete PRD deliverable. It does not approve a baseline, freeze scope, authorize architecture or implementation, or close Phase 000/001 dependencies.

## B.1.14 Section assessment

| Planning component | Status |
|---|---|
| Identity, vision, mission, and product definition | Drafted as proposals; name remains provisional |
| Problem, causes, user statement, and opportunities | Hypotheses; founder/user evidence absent |
| Value proposition and product principles | Drafted; benefits unmeasured |
| Requirement mapping | Candidate mapping only; FR crosswalk/gaps unresolved |
| Scope and metrics | Preserved as proposal; candidate inventories conflict; calculator outputs excluded |
| Validation and founder-input needs | Drafted; no research or product experiments performed |
| PRD integration | Input only; not the complete PRD |
| Formal product/MVP approval | Pending / not authorized |

**Part B, Section 1 status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** No new user research, tests, productivity measurements, dependency closure, formal requirement approval, MVP freeze, or phase progression is claimed.
