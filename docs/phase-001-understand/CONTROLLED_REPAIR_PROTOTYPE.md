# MNR-003.06 — Controlled Repair Prototype Specification

**Status: CONDITIONAL REPAIR PREPARATION — IMPLEMENTATION BLOCKED.** This document is a proposed, bounded repair experiment specification. It is not a repair engine, tested scoring algorithm, approval subsystem, actual repair proposal, or evidence of repaired execution. Phase 001 remains PLANNED/NO-GO under DEP-001/002.

## Purpose and non-goals

Specify how a future prototype could classify one confirmed pre-action missing-locator failure, discover and rank bounded candidates, explain a proposed one-field patch, require genuine human approval of the exact proposal, and keep the original workflow intact. Execution approval is separate from Codex implementation authorization. No actual repair proposal or application-level approval was created in this task.

Out of scope: general website healing, automatic approval/execution, AI-generated selectors/code, full CSV verification, production version management, external sites, and marking a repaired revision verified/accepted. Full output verification remains MNR-003.07.

## Readiness and prerequisite evidence

| Prerequisite | Observed status | Effect |
|---|---|---|
| Formal phase entry | Phase 001 PLANNED/NO-GO; DEP-001 BLOCKED, DEP-002 OPEN, DEP-004 IN_PROGRESS, DEP-013 UNVERIFIED | Executable prototype and formal progression remain blocked. |
| MNR-003.02 V1/V2 fixture | Documentation only; no site, mutation, controls or startup procedure | Cannot reproduce the baseline or changed-locator failure. |
| MNR-003.03 Recorder | Documentation only; no actual raw event export | No actual recording evidence. |
| MNR-003.04 workflow generator/schema | Documentation only; no schema file, validator, generator or workflow JSON | No accepted workflow contract to patch. HRC-013 remains open. |
| MNR-003.05 executor/failure contract | Documentation only; no executor, actual V1 result or structured runtime failure | Cannot classify a real failure. HRC-014 records the missing failure contract. |
| Experiment identifiers | Task prompt calls mutation/candidates/approval EXP-005–007; repository has different stable EXP-005/006 assignments | HRC-011/HRC-015 remain open; no experiment register IDs changed. |

The supplied task explicitly permits repair architecture, eligibility/candidate/scoring/proposal/approval contracts and test cases when formal restrictions block code. This preparation does not waive phase gates or authorize browser repair.

## Controlled baseline and failure classification

Candidate experiment: V1 export locator `#export-csv`; V2 changes the same semantic control to `#download-report` while keeping filters/data/action meaning unchanged. These are owner-supplied proposed fixture details, not a running test site.

Only a confirmed `LOCATOR_NOT_FOUND` on the declared primary locator, before the intended action occurs and with known-safe preceding steps, may enter the initial repair-eligible path. First confirm the missing target did not produce a download or other side effect. If the failure is after a click or download wait, the action state is uncertain, execution reports another failure type, schema/origin/policy is invalid, or the workflow includes unsupported/sensitive actions, stop as `NOT_ELIGIBLE` or `outcome_unknown`. Do not replay when previous effects cannot be ruled out.

Failure classification must come from a real structured executor result tied to the exact workflow step, action, locator and run context. A timeout or browser-process failure is not evidence that a selector is missing. The executor/failure contract is not implemented, so this mapping remains proposed under HRC-014.

## Candidate discovery and hard safety gates

Inspect only permitted metadata for elements in the approved local fixture and relevant approved container: bounded element ID, tag/control type, semantic role, approved accessible/visible label, trusted fixture operation metadata, visibility/enabled state and matching count. Do not collect full page text/HTML, unrelated DOM, credentials or arbitrary browser information. Fixture operation metadata must come from a trusted local policy, not the candidate or page content alone.

Before scoring, reject candidates that fail any hard gate:

- Exact approved origin, route, page variant and operation context.
- Supported action compatibility for the failed step.
- Candidate exists and resolves uniquely in the current page/context.
- Candidate is visible and enabled under the approved policy.
- No uncertain side effect or unsupported/sensitive workflow operation.
- The candidate does not alter intended operation, report filters, destination, output oracle or security policy.

Zero candidates yields `NOT_ELIGIBLE`; multiple viable candidates or nonunique resolution yields `AMBIGUOUS` and abstention. A score never overrides a failed hard gate.

## Proposed deterministic scoring rubric

Weights and thresholds below are copied from the owner-supplied task prompt. They are engineering heuristics, not calibrated probabilities or measured accuracy. There are no actual candidate scores in this task.

| Criterion | Weight | Evidence required |
|---|---:|---|
| Semantic role compatibility | 20 | Exact allowed role/action mapping from verified fixture metadata. |
| Intended action compatibility | 25 | Trusted fixture policy confirms candidate performs the same declared operation. |
| Approved label similarity | 20 | Compare only bounded approved labels with a deterministic, versioned normalization/similarity rule. Exact rule must be fixed before trials. |
| Approved container context | 15 | Match the reviewed report/export region identifier; no unrestricted ancestor text capture. |
| Locator metadata compatibility | 10 | Candidate exposes a supported, stable locator representation with bounded value. |
| Visibility and enabled state | 10 | Current DOM state satisfies required visible/enabled predicates. |
| **Total** | **100** | Hard gates run first. |

Task-proposed acceptance: score at least 80/100 and lead over next viable candidate by at least 15 points. Otherwise reject or mark `AMBIGUOUS`. Freeze metric implementation, rounding, missing-metadata handling, threshold and candidate denominator before evaluation; do not tune after observing outcomes. Do not describe the score as confidence/probability. No criteria, score, denominator or accuracy result has been measured.

## Repair proposal and exact human approval

A future proposal should bind at minimum:

- Proposal schema/version and unique proposal ID.
- Workflow ID, revision and canonical content hash.
- Failed run/step ID, action, failure code and original primary locator.
- Exact candidate locator and exact one-field patch operation.
- Candidate score, criterion breakdown, next-best score/margin and hard-gate evidence references.
- Trusted fixture/policy ID and hash, exact origin/route/variant, current context identity and proposal creation/expiry.
- Status `AWAITING_APPROVAL`; verification required; source evidence references.

Approval is a distinct human decision over this exact proposal, not a boolean in editable workflow JSON. A future trusted local approval record must bind the proposal hash, workflow hash/version, exact locator patch, origin, policy hash, expiry and single-use nonce; record APPROVE or DENY and decision time. Never fabricate the owner's decision. Missing, denied, expired, replayed, changed, stale, context-mismatched or already-consumed approvals block execution. Candidate uniqueness and policy compatibility must be checked again at approval consumption.

## Patch, replay and lifecycle rules

- The sole permitted mutation is the primary locator field on the exact failed step. Reject any patch that changes action type/value, report category/period, route/origin, verification conditions, other steps or security policy.
- Preserve original workflow bytes/hash/revision immutably. Create a pending child proposal/revision with parent hash and patch; do not overwrite or activate it.
- Revalidate the complete patched workflow against the accepted schema and independent runtime policy before replay.
- Use the existing approved MNR-003.05 executor; do not create a second execution engine. Replay only a reviewed, read-only, idempotent W-01 workflow in a fresh isolated context after genuine approval. If prior side effects are uncertain, block replay.
- On approved repaired execution success, remain `VERIFICATION_PENDING`. MNR-003.07 must independently verify actual output before `VERIFIED`; later authorized persistence is required before `REVISION_ACCEPTED`.
- Preserve failure and denied/abstained proposals. No automatic fallback, retry, healing chain, or second repair attempt.

Candidate lifecycle states: `FAILURE_DETECTED`, `NOT_ELIGIBLE`, `CANDIDATE_DISCOVERED`, `AMBIGUOUS`, `AWAITING_APPROVAL`, `APPROVED`, `DENIED`, `REPAIR_EXECUTION_FAILED`, `VERIFICATION_PENDING`, `VERIFIED`, `REVISION_ACCEPTED`. The final two are reserved for genuine later verification/persistence evidence and cannot result from selector success alone.

## Current disposition

Conditional repair design is prepared. No experiment, simulator, candidate discovery, scoring, human approval, patch, repaired run or test has occurred. Resolve phase gates, HRC-011/013/014/015, and implement/validate the fixture, Recorder, workflow generator and executor under separately permitted tasks before considering repair work. See [test plan](CONTROLLED_REPAIR_TEST_PLAN.md) and [EVD-001-022](../../evidence/001-understand/MNR-003.06/EVIDENCE_RECORD.md). Do not begin MNR-003.07 automatically.
