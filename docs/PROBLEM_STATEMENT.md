# MANORAX Preliminary Problem Statement

## Document control

| Field | Value |
|---|---|
| Status | Conditional hypothesis-led draft; founder-specific problem remains incomplete; Phase 001 remains PLANNED/NO-GO |
| Task reference | MNR-001.05 as supplied in the current owner prompt; conflicting MNR mappings remain unresolved and original Handbook provenance is unverified |
| Evidence basis | Owner-supplied project objective, repository records, and read-only inspection recorded in EVD-001-007; no personal workflow detail or user research supplied |
| Last updated | 2026-12-11 |
| Owner review | Pending |

This document is a provisional problem framing, not a validated market need, approved product requirement, architecture, or claim about the performance of existing automation products. An owner-supplied Handbook V3.0 copy was inspected in a prior task, but its authoritative provenance/completeness and an approved Phase 000 handover remain unverified/unavailable.

## Executive summary

MANORAX investigates whether people with recurring browser-based work can reduce repeated manual effort while retaining control and verifying that the intended result actually occurred. A related hypothesis is that workflows tied to website structure can require maintenance when that structure changes. The owner-supplied objective proposes local-first recording, structured workflows, deterministic execution, bounded failure handling, controlled repair proposals, and outcome verification. These are planned product capabilities, not evidence that the problem is common or that the proposed approach solves it.

No genuine founder task, manual workflow, frequency, timing, error, workaround, prior automation attempt, interface-related failure, expected result, or personal motivation was found in the inspected repository or supplied in the owner's latest messages. Founder-specific findings therefore remain **UNKNOWN / OWNER INPUT REQUIRED**. The owner's statement that the task is complete and authorization to improve the documentation do not provide personal-problem evidence. The illustrative workflow and all pain/cause claims below are hypotheses for later validation.

## Project context

The repository records a proposed local-first browser automation objective: record user demonstrations, create reusable structured workflows, execute supported tasks deterministically, detect supported failures, propose controlled repairs, and verify outcomes. `README.md`, the Project Overview, and the interim requirements baseline derive from owner-supplied instructions. Their presence is not independent user or market evidence. Detailed requirements remain subject to the unavailable Handbook V3.0 and owner-approved handovers.

## Founder problem record

**Current finding: NOT ESTABLISHED — OWNER INPUT REQUIRED.** The owner has not supplied a specific personal repetitive browser task in the repository materials inspected or in the latest messages. The task brief explicitly cautions against assuming report downloads, educational-resource collection, or another example is personal experience. No such experience is attributed to the owner here. See [Founder Problem Record](phase-001-understand/problem-definition/FOUNDER_PROBLEM_RECORD.md) for the structured intake fields.

## Primary problem definition

**Preliminary primary problem (HYPOTHESIS):** Some people may repeatedly perform browser activities that require manual navigation, repeated actions, and checks. For those people, the work may consume meaningful active human time or create opportunities for mistakes. The affected population, task frequency, burden, and value of automation are unknown and require evidence.

This framing is derived from the owner-supplied product objective and prompt, not interviews, observations, or measurements. It does not claim every browser task is repetitive or inefficient.

## Secondary automation reliability problem

**Preliminary secondary problem (HYPOTHESIS):** Browser workflows that rely on page structure, selectors, or identifiers may stop locating intended elements when a site changes. The frequency, severity, repair cost, and relative resilience of existing tools have not been researched for this task. Changes do not necessarily cause failures, and no competing product is characterized here.

## Actual outcome verification problem

**Problem framing (HYPOTHESIS):** Completing a browser action does not by itself prove that its intended effect occurred or that produced data is correct. The relevant outcome checks vary by task and must be defined against an expected result. No workflow outcome has been measured in this task.

## Trust and control framing

Whether potential users require local processing, transparent logs, permission limits, approval before consequential actions, or safe abstention is an open research question. These are design constraints and hypotheses, not validated preference claims. Repository security rules already prohibit credential/OTP/payment capture, authentication or CAPTCHA bypass, unrestricted AI-generated browser code, and unsafe ambiguous repairs.

## Preliminary affected users

The following segments are carried from the owner-supplied task brief and are **candidate research populations**, not validated users or personas. Examples below are prompts for discovery, not claims that the segment performs the activity or experiences the pain.

| Candidate segment | Possible recurring browser activity (illustrative) | Possible pain hypothesis | Expected task outcome to define | Potential adoption constraint to ask about | Research question |
|---|---|---|---|---|---|
| Students | Repeating a permitted course/admin portal task | Re-navigation or repeated entry could take effort | Correct requested portal result, verified against the task | Account/privacy rules, accessibility, school policy | Does any recurring permitted portal task take enough effort to justify automation? |
| Researchers | Repeating a permitted search or metadata collection task | Repetition or format changes could complicate collection | Complete, correctly attributed structured records | Source terms, provenance, data quality, research ethics | Which steps are repeated, and how is completeness/accuracy checked? |
| Professionals | Repeating an approved work portal process | Manual repetition could compete with other work | Correct record/report/update without unauthorized action | Employer policy, data sensitivity, approval requirements | Which work task is both repetitive and permitted to automate? |
| Developers | Repeating a web-based development/admin workflow | UI changes could affect a brittle routine | Intended change completed with checks and traceable state | Access controls, auditability, technical setup | What breakages occur in existing UI workflows, if any? |
| Data analysts | Repeating a permitted extraction/export step | Repeated export or checking could require effort | Correct, complete dataset with defined schema/quality checks | Data permissions, sensitive data handling, reproducibility | What data-quality conditions determine that an export is correct? |
| Small businesses | Repeating an authorized business portal task | Repeated operations could be time-consuming to manage | Correct business record or report with review trail | Cost, setup effort, access policy, impact of errors | Which process is frequent enough and low-risk enough to study? |
| HR teams | Repeating an authorized HR-system navigation or report task | Repetition may be burdensome; sensitive records raise risk | Correct permitted result with strict data minimization | Employee privacy, approvals, retention, audit requirements | Which tasks are permitted to automate without exposing personnel data? |
| Operations teams | Repeating a permitted status/report workflow | Repeated checks could add effort or miss a state change | Correct state/report and explicit confirmation | Reliability, escalation, service policy, change control | What outcome signal is authoritative for the workflow? |
| Freelancers | Repeating an authorized client/admin portal task | Client-specific differences could complicate reuse | Correct task result for the right client/context | Client consent, confidentiality, account separation | What varies between clients, and what must remain human-approved? |
| QA teams | Repeating a permitted web regression/check workflow | UI changes or weak assertions could reduce confidence | Verified expected behavior/output, including clear failures | Test environment, safe data, repeatability, tool compatibility | Which result assertions catch failures beyond action completion? |

No segment is prioritized yet. Prioritization is pending the founder's actual problem and feasible, consent-based research access. See [Research Questions](phase-001-understand/problem-definition/RESEARCH_QUESTIONS.md) for cross-segment methods and limits.

## Current-state workflow

**Illustrative only; not the owner's observed workflow.** A person starts with a goal and a browser in some initial state; opens or navigates to a site; locates information or controls; repeats actions and decisions; handles unexpected page states; obtains an output; and checks that output against the goal. Each step is generic and must be replaced with an owner-described workflow before it can be treated as evidence. No credentials, private URLs, or account details belong in the eventual record.

The handbook-proposed demonstration scenarios remain distinct from founder discovery: W-01 report download (proposed flagship demo; actual correct CSV as target outcome), W-02 read-only extraction (verified structured extraction), and W-03 sandbox form behavior (with approval and duplicate-action protection). None is claimed as the owner's personal task, and none is implemented here.

## Pain points and root-cause hypotheses

Potential pain points and their evidence labels are in the [Pain-Point Register](phase-001-understand/problem-definition/PAIN_POINT_REGISTER.md). No impact score, frequency, causal relationship, or consequence is measured. A preliminary Five Whys/cause-category analysis is in that register and [Problem Hypotheses](phase-001-understand/problem-definition/PROBLEM_HYPOTHESES.md). It is an investigation aid, not an observed root-cause finding.

Potential consequences to measure, if a relevant task is established, include active human time, elapsed runtime, repeated navigation/actions, input corrections, missed or incorrect outputs, recovery effort, maintenance effort after interface changes, and user confidence or willingness to adopt. No losses, time savings, error rate, or satisfaction result is asserted.

## Existing solution research requirements

No competitor comparison, tool evaluation, or independent product-performance claim was performed for this task. Future research should define comparable workflows and evidence first, then inspect primary product documentation and conduct reproducible, permission-safe trials where authorized. Questions include setup burden, supported sites/actions, workflow representation, selector resilience, failure handling, repair approval, outcome checks, local/cloud processing, data handling, and cost/operational constraints. See the research mapping; the owner-provided MNR-002.* identifiers there are organizational references from the prompt only, not verified original handbook IDs.

## Proposed solution direction

The owner-supplied direction is to explore reusable structured browser workflows with bounded deterministic execution, controlled failure/repair proposals, and explicit outcome checks, guided by local-first processing. Its feasibility, usability, safety, and comparative value are not established. P1 and future capabilities remain secondary to validating a genuine task and a narrow MVP need. This document does not approve module design or architecture.

## Problem-to-capability traceability

The capability names below come from the owner-supplied MNR-001.03 brief and are treated as **conceptual proposals**, not approved architecture or implemented modules.

| Problem hypothesis | Proposed capability relationship | Evidence/status |
|---|---|---|
| PRB-001–003: repeated actions, navigation, possible input mistakes | Recorder and Studio may capture and manage structured workflows | Hypothesis; no founder workflow or observed error |
| PRB-004–005: possible failures after interface change and maintenance burden | Engine may execute supported steps; Heal may diagnose eligible failures and propose controlled recovery | Hypothesis; no failure sample or comparative tool study |
| PRB-006: intended result may not follow from successful action | Verify may check task-specific expected outcomes | Hypothesis; no outcome benchmark |
| PRB-007–008: configuration complexity and repair opacity | Studio, Monitor, and reviewable Heal proposals may expose workflow and execution state | Hypothesis; no user preference evidence |
| PRB-009–010: sensitive-data exposure and external dependencies | Shield, Vault, and the local-first principle may inform permission, persistence, and data-boundary questions | Requirement direction from owner instructions; design and controls not approved or implemented |

No component boundary, API, data model, implementation, or architecture decision is made by this mapping.

## Problem boundaries

For future authorized discovery and design, the supplied brief proposes an MVP boundary of authorized browser interactions, supported top-level DOM activity, validated structured workflows, deterministic execution, eligible locator-failure investigation, controlled recovery proposals, human approval, actual outcome verification, and local-first processing. Proposed exclusions are unauthorized access; capture of credentials, OTPs, or payment data; authentication/CAPTCHA bypass; unrestricted generated-code execution; unsupported cross-origin frames, multi-tab or desktop automation; unsafe automatic retries; and ambiguous automatic repairs. These boundaries preserve current owner instructions and require reconciliation with the Handbook V3.0 before they are treated as complete approved product requirements.

## Hypothesis register and research questions

The ten supplied hypotheses HYP-001–HYP-010 are recorded without verification in [Problem Hypotheses](phase-001-understand/problem-definition/PROBLEM_HYPOTHESES.md). Research questions, future-task mapping, and observable outcomes are in [Research Questions](phase-001-understand/problem-definition/RESEARCH_QUESTIONS.md). Task mappings beyond MNR-001 are owner-prompt subdivisions with unverified original provenance; no later task is started by this draft.

## Measurable success indicators

Candidate measures for later approved baseline/feasibility work: manual task duration; active human time; automated elapsed execution time; initial setup time; human intervention time; maintenance time; verified normal replay success; verified correct repair success; wrong repair rate; safe abstention rate; actual outcome accuracy; and user satisfaction. Each needs a task definition, observation method, sample and denominator. Active human time must be reported separately from elapsed runtime. No target values, benchmark, productivity improvement, stretch-target achievement, or result is claimed here.

## Evidence classifications

| Claim/source | Classification | Limitation |
|---|---|---|
| Project objective and proposed user segments | OWNER_REPORTED | Supplied instructions/brief; not independent research |
| Repository content and absence of founder task in inspected records | OBSERVED (repository inspection) | Limited to inspected workspace files; does not establish what the owner has experienced elsewhere |
| Recurrence, effort, error opportunities, selector fragility, need for local control, and differentiation | HYPOTHESIS / UNVERIFIED | Requires owner input and later evidence |
| Personal workflow, its frequency, time, workaround, observed failures, and outcome | UNKNOWN / OWNER INPUT REQUIRED | Not supplied; not recorded or inferred |
| Competitive capabilities and comparative limitations | NOT_RESEARCHED | No product comparison conducted |
| Success metrics | PROPOSED | No baseline or observed result |

## Outstanding dependencies and limitations

- Phase 000 remains formally blocked; Phase 001 entry is NO-GO pending approved handover/owner acceptance.
- MNR-001.01 and MNR-001.02 are prepared for review, not owner-approved; exact competition rules remain unresolved.
- The original Handbook V3.0 is unavailable (SET-005); requirements, task provenance, architecture and acceptance criteria cannot be reconciled.
- The owner has not supplied the personal problem/task details needed for founder discovery; the intake explicitly marks each missing field unknown. Documentation authorization does not substitute for this evidence.
- Detailed task selection and timing remain future work; no timing or interview research was performed.
- SET-002/003/004/012/015 and inherited dependencies remain open as recorded; this document closes none of them.
- MNR-002.* and MNR-003.* labels appear only as owner-supplied organizational mappings in the current task brief; repository backlog provenance remains unresolved.
- No interviews, surveys, competitor research, application implementation, tests, or production validation were conducted.

## Owner review status

**PENDING.** Review the conditional framing, provide a genuine personal browser task only if you choose to share one, and identify any corrections to the proposed problem boundaries or target segments. The owner authorized documentation implementation on 2026-12-11; this is not review or acceptance of the problem definition. Formal task completion and Phase 001 entry require the applicable source, handover, evidence, and owner-review gates; this draft does not satisfy or waive them.

### Related records

- [Founder Problem Record](phase-001-understand/problem-definition/FOUNDER_PROBLEM_RECORD.md)
- [Pain-Point Register](phase-001-understand/problem-definition/PAIN_POINT_REGISTER.md)
- [Problem Hypotheses](phase-001-understand/problem-definition/PROBLEM_HYPOTHESES.md)
- [Research Questions](phase-001-understand/problem-definition/RESEARCH_QUESTIONS.md)
- [Phase 001 task tracker](phase-001-understand/TASK_TRACKER.md)
- [MNR-001.01 handover verification](phase-001-understand/PHASE_000_VERIFICATION.md)
- [MNR-001.02 competition baseline](phase-001-understand/competition/README.md)
