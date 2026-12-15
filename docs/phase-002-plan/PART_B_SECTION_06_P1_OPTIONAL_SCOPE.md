# MANORAX Phase 002 — Plan
## Part B — Product Requirements and MVP Scope
### Section 6 — P1 Optional Enhancements and Conditional Scope

**Source:** Owner-supplied Phase 002 P1 proposal and repository requirements registers
**Associated work units:** MNR-004 and MNR-005
**Status:** Conditional planning draft; optional scope not approved for implementation
**As-of date:** 2026-12-15

> Formal Phase 002 entry remains NOT MET / NO-GO. This section defines proposed optional scope only. No P1 feature is authorized for implementation, and mandatory P0 work remains subject to reconciliation, feasibility, safety evidence, owner approval, and formal phase gates.

## 6.1 Scope hierarchy and rule

The supplied Phase B proposal groups 23 candidate capability rows into 12 P0, 6 P1, and 5 P2. The repository also contains a separate 45-row candidate inventory (20 P0, 10 P1, 15 future). These counts and IDs conflict and are not a frozen baseline.

P1 means optional to implement. If any P1 feature is implemented later, its applicable privacy, security, reliability, accessibility, verification, and regression requirements become mandatory for that implementation. Optional features must extend verified P0 foundations and must not make mandatory functionality depend on the P1 feature.

## 6.2 Six supplied P1 categories

The supplied P1-01–P1-06 labels are proposed administrative IDs, not Handbook IDs or approved functional requirements.

| Proposed ID | Optional capability | Intended purpose | P0 foundation (proposed) |
|---|---|---|---|
| P1-01 | Workflow scheduling | Trigger an eligible saved workflow at a configured time or recurrence. | Valid workflow/version, permissions, execution monitoring, actual outcome validation, concurrency and approval controls. |
| P1-02 | AI-assisted repair | Assist with bounded explanation or interpretation of eligible repair candidates. | Supported failure classification, candidate constraints, human approval, verification, permissions, and sensitive-data policy. |
| P1-03 | Advanced analytics | Summarize actual workflow/run/failure/verification history. | Reliable execution records, correct outcome states, version history, and privacy controls. |
| P1-04 | Notifications | Communicate selected actual run, failure, approval, or verification events. | Truthful monitoring, approval state, verified outcome state, and sanitized records. |
| P1-05 | Workflow templates | Provide reusable starting workflows for supported tasks. | Stable structured workflow format, validation, management/versioning, permissions, outcome expectations. |
| P1-06 | Import/export improvements | Improve portability and exchange of supported workflow definitions. | Stable validation, management/versioning, permission checks, and secret filtering. |

The dependency matrix is conceptual and not a strict implementation sequence or architecture. Any feature can be reconsidered only after relevant foundations and risks have evidence.

## 6.3 P1-01 — Workflow scheduling

Potential optional behavior includes one-time or recurring local schedules and visible schedule status/history. Scheduling must not bypass current workflow validity, version association, origin/action permissions, run bounds, approval requirements, or outcome verification. It must not create overlapping execution where the approved concurrency policy disallows it. Missed-run behavior, pause/disable, timezone handling, recurrence types, cancellation, and schedule-trigger audit records remain open requirements/design questions.

## 6.4 P1-02 — AI-assisted repair

AI assistance may be considered for explaining supported failures or interpreting candidate evidence. It remains advisory: deterministic controls independently determine eligibility, validate structured outputs, enforce permissions, require genuine approval, and verify the actual outcome. AI must not generate and execute unrestricted browser code, approve its own proposal, change expected assertions, or expand authorized scope.

External content and page text must be treated as untrusted, including prompt-injection attempts. Any later external model integration would require separate owner authorization, approved opt-in, data minimization/redaction, output validation, cost/request limits, logging policy, and a tested fallback. No provider, model, API contract, price, budget, or data-transfer rule is selected here. Mandatory core behavior must continue when AI is disabled or unavailable.

## 6.5 P1-03 — Advanced analytics

Potential summaries include actual run counts, verified success/failure, failure categories, repair proposals/decisions, durations, and version outcomes. Analytics must be calculated from genuine records with explicit definitions, denominators, time windows, and treatment of failed/incomplete runs. It must distinguish attempted actions from outcome-verified success and must not present hypothetical productivity or market claims as actual results. Data retention and privacy rules remain subject to NFR and owner review.

## 6.6 P1-04 — Notifications

Potential channels include an in-product notification view or other separately approved channels. Notifications may report actual run states, failures, pending approval, or verification results. Delivery itself must not authorize a repair, alter execution outcome, or imply successful completion. Apply user preferences, duplicate/suppression rules, privacy protection, and sanitized content; external delivery channels require separate assessment/authorization.

## 6.7 P1-05 — Workflow templates

Templates may offer validated starting structures for supported tasks. An instantiated workflow remains subject to the same independent validation, permission, expected-outcome, versioning, and security requirements as any other workflow. Templates must not contain credentials, silently expand origin/action scope, or carry execution authority. Template provenance, update policy, and any template distribution mechanism remain unresolved.

## 6.8 P1-06 — Import/export improvements

Improved portability may include user-facing export/import flows and clear validation feedback. Export must exclude prohibited secrets and unauthorized information. Imported content is untrusted and must be validated against the approved workflow format, action allowlist, version rules, permission model, and expected-outcome policy before it can become executable.

**Basic import remains a source conflict:** Handbook FR-02, as recorded in the repository register, includes validation of workflow schema/imports, while the supplied P1 category describes import/export improvements. Do not silently defer or remove basic validated import, nor treat enhanced import/export UX as mandatory P0, until the source and scope are explicitly reconciled.

## 6.9 Advanced editor and other source reconciliation

The Handbook-derived source register also identifies an advanced editor as optional. The six-category owner proposal does not list it as a separate P1 category. Preserve this as an unresolved scope item; do not create P1-07 or adopt a visual graph editor as required. Basic workflow inspection/editing/validation/version management may be P0 candidate scope, but coverage in supplied FR-001–FR-012 remains open. Conditional branching, loops, drag-and-drop graph editing, and collaborative editing need explicit classification and approval.

The source register also contains P2/future capabilities beyond the supplied five-item list (for example, external integrations, enterprise identity, and autonomous-agent concepts). Preserve source and HRC records; do not expand P1/P2 silently. The 23-row and 45-row inventories require row-level reconciliation.

## 6.10 P1 risk and cost considerations

| Risk | Potential impact | Planning response |
|---|---|---|
| Optional scope expansion | P0 completion delayed | Keep P0 readiness a prerequisite; available capacity must be evidenced. |
| Scheduled execution | Overlap, stale approval, or unintended side effects | Revalidate permissions and workflow state at trigger time; preserve bounds and concurrency. |
| AI suggestion treated as authority | Unsafe or incorrect repair | Advisory only; independent validation and human approval. |
| Prompt injection or untrusted content | Attempted control bypass | Treat content as data; retain independent enforcement. |
| External AI dependence or cost | Core unavailability or unexpected expense | Optional opt-in, explicit budget review, isolation, and fallback; no provider/cost is selected. |
| Incorrect analytics | Misleading performance/productivity claims | Use actual records, precise metrics, denominators, and limitations. |
| Notification leakage | Sensitive information disclosure | Sanitize and limit content; review channel and user preferences. |
| Untrusted templates/imports | Invalid or unauthorized workflow actions | Validate independently before executable status. |
| Regression from optional changes | Previously verified P0 behavior breaks | Re-run affected mandatory functional/security/regression acceptance. |

These are risk topics to reconcile with the existing project risk registers, not newly approved risk IDs. No hypothetical AI pricing or analytics values are treated as project facts.

## 6.11 Optional-feature prioritization and implementation gate

The supplied weighted prioritization criteria and proposed feature order are decision aids only. Their weights, scores, relative complexity estimates, and sequence are not measured or approved. Security and mandatory release criteria are hard gates, not score factors. It is acceptable to implement no P1 capability in the initial release.

Before any P1 implementation is considered, the applicable governance process should establish: formal phase authorization; relevant P0 functionality and acceptance verified; safety/security constraints satisfied; exact P1 scope and dependencies; available capacity and any external costs; privacy/security review; feature isolation and disable/fallback behavior; validation and P0 regression plan; and explicit owner implementation approval. This list supplements but does not replace the master phase handover and change-approval protocol. Current authorization does not pass these gates.

## 6.12 Traceability, acceptance, and evidence

Future traceability should link each optional capability to preserved FR/NFR IDs, approved scope, P0 prerequisites, acceptance scenarios, risks, implementation records, and actual validation evidence. Proposed P1 acceptance scenarios in the attachment are not adopted as canonical test IDs; the source reports 52 proposed scenarios, all NOT_RUN. Review them for duplication with P0/FR/NFR acceptance before adoption.

If later implemented, evidence should include actual schedule configuration and concurrency tests; sanitized AI requests/responses, actual model metadata, fallback and security tests; analytics inputs and independently checked calculations; notification events/delivery and privacy checks; template instantiation/validation/execution; and export/import fixtures with negative validation results. If not implemented, record the actual deferral reason without creating artificial evidence.

## 6.13 Dependency status preservation

Use the [current dependency register](../phase-001-understand/DEPENDENCY_REGISTER.md), not the attachment's stale “all unresolved” summary. DEP-001 source authority is resolved by owner confirmation; DEP-009 MIT intent is approved only for original owner-authored software; DEP-013 administrative topic-level mapping is owner-approved but not one-to-one. Other dependencies retain their recorded OPEN, PARTIAL, IN_PROGRESS, BLOCKED, or OWNER_VERIFICATION_REQUIRED states. None is closed, waived, or deferred by this section.

## 6.14 Section assessment

| Area | Status |
|---|---|
| Six supplied P1 categories | Preserved as optional candidates |
| P0 prerequisite relationships | Proposed; not verified |
| AI, scheduling, data, and notification boundaries | Drafted; no integration or external operation authorized |
| Advanced editor classification | Open; no new P1-07 created |
| Basic import versus enhanced import/export | Open source/scope reconciliation |
| Prioritization, complexity, order, and cost | Unmeasured proposals only |
| P1 acceptance scenarios | 52 proposed by source; NOT_RUN and not canonicalized |
| P1 implementation authorization | Not granted |
| Formal Phase 002 entry | NOT MET / NO-GO |

**Part B, Section 6 status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** No P1 feature, external API, schedule, notification, analytics, or template operation was implemented or tested.
