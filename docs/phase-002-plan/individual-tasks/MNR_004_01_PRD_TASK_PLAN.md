# MANORAX Phase 002 — Individual Task Plan

## MNR-004.01 — Product Requirements Document (PRD)

**Plan status:** Conditional planning draft; review pending
**Task label status:** Owner-supplied administrative subdivision; not an original Handbook task ID
**Phase authorization:** Conditional Phase 002 planning only; formal entry remains NOT MET / NO-GO
**As-of date:** 2026-12-15

> This artifact plans one task only. It does not execute MNR-004.01, create the PRD, approve requirements, freeze MVP scope, close dependencies, or authorize formal phase progression. Section 22 is a prompt for a later task execution.

## 01. Task identity and current status

| Field | Current record |
|---|---|
| Task label | MNR-004.01 — PRD (owner-supplied administrative subdivision) |
| Parent work unit | MNR-004, an owner-accepted Handbook work-unit label |
| Source of subdivision | Owner-supplied Phase 002 task breakdown; fractional labels are organizational, not Handbook identifiers |
| Phase | 002 — Plan; conditional preparation only |
| Primary artifact planned | `docs/phase-002-plan/PRD.md` |
| Current PRD state | Not created by this task-plan preparation; Section B.1 is planning input, not a completed PRD |
| Product/requirements approval | Pending; no requirements baseline or MVP freeze is authorized |
| Task-plan state | Prepared as a proposed strategy; execution and resulting PRD review remain outstanding |

## 02. Detailed task description

Prepare a concise, source-traceable Product Requirements Document that describes the intended MANORAX product, problem evidence state, intended users, user needs, product objectives, proposed value, candidate scope, user-facing outcomes, constraints, assumptions, risks, dependencies, and approval state. Keep product-level outcomes separate from detailed software behavior, architecture, implementation choices, and test results.

The PRD must accurately reflect current repository records and the owner-confirmed Handbook V3.0 where its content has been verified. The owner confirmed the complete external Handbook copy as authoritative on 2026-12-14. Its identity, hash, extraction/review scope, and limits are recorded in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md`; the PDF is outside the repository and its visual rendering was not performed. Use the current requirements register and source references; do not imply the PDF was reopened during PRD drafting unless it actually was.

Treat all product capabilities as planned. The founder problem and personal workflow are not established (DEP-014 open); user demand, market value, measured time savings, feasibility, safety, competition eligibility, and product performance must not be claimed without evidence. Keep the PRD labeled DRAFT / OWNER REVIEW PENDING.

## 03. Task objectives

1. Create one coherent product-level description using current approved identity decisions and their limits.
2. State the product problem as an evidence-qualified hypothesis, separating owner/product statements from actual research.
3. Describe intended user groups and needs using existing hypothetical research records without presenting personas as validated people.
4. State proposed product vision, mission, objectives, and value proposition without presenting benefits as measured results.
5. Describe proposed user journey and product outcomes at a high level, with detailed behavior deferred to SRS, stories, use cases, and acceptance artifacts.
6. Summarize P0/P1/P2 candidate scope and non-goals while preserving the 23-row versus 45-row inventory conflict and open scope decisions.
7. Identify assumptions, constraints, risks, dependencies, source conflicts, success-measurement approach, and approval status with links to their canonical records.
8. Produce a reviewable draft and report only actual validation and evidence.

## 04. Importance and competition alignment

The PRD is a product-planning input for later requirements, MVP-scope, backlog, and acceptance work. It should make clear what problem the product intends to address and what evidence would be needed to justify the product and candidate scope.

The Handbook contains an owner-supplied competition framework, but DEP-003 remains open: the exact event edition, official rules, eligibility, dates, and deliverables have not been verified. The PRD may mention competition context only as unverified planning context with a source link. It must not claim eligibility, compliance, scores, judging outcomes, or a competition-driven product requirement without official evidence.

## 05. Task scope

### Included

- Inspect repository instructions, source/decision registers, Phase 002 entry/status records, relevant PRD input, and existing product/user research records.
- Prepare `docs/phase-002-plan/PRD.md` as a conditional planning draft.
- Use existing source summaries and owner-supplied material with provenance and limitations.
- Describe evidence-backed statements, hypotheses, proposed scope, non-goals, and unresolved decisions separately.
- Include product-level objectives and candidate outcome measures; leave numerical targets/baselines unset unless justified by an approved source.
- Link to SRS/FR/NFR, user story/use case, MVP scope, risks, assumptions, dependency, conflict, and phase-gate sources rather than duplicating their full contents.
- Update the Phase 002 tracker, documentation index, and Codex usage log with actual work and validation.
- Validate changed Markdown links, whitespace, status consistency, and source references.

### Product-level PRD content expected

Document control and approval; summary; source/authority and terminology; product purpose and proposed definition; problem statement and evidence; intended users and needs; objectives and exclusions; proposed value proposition; high-level user journey; capability/scope overview; success measures and measurement method; constraints; assumptions; dependencies; risks; release/use context; unresolved decisions; traceability; approval and revision history.

## 06. Out-of-scope activities

- Formal Phase 002 entry, Phase 001 closure, Phase 003 design, or any production implementation.
- Final approval of the PRD, requirements, source hierarchy, user personas, target market, or MVP scope.
- Writing the SRS, canonical user-story/use-case set, acceptance-test suite, full backlog, architecture, or implementation plan for other tasks.
- New founder/user/market/competitor research, participant contact, surveys, interviews, observation, or timing without separate authorization and required consent/privacy controls.
- Product, browser, security, feasibility, accessibility, or performance testing; no new experiment is part of this PRD drafting task.
- Installing software, changing the environment, external service or GitHub changes, publication, deployment, or brand/legal clearance.
- Staging, committing, pushing, or merging. These require separate explicit authorization for the exact Git operation/change set.

## 07. Required inputs

Use current repository contents at execution time; confirm paths/status rather than trusting this plan as an immutable snapshot.

| Input | Use | Limitation to preserve |
|---|---|---|
| [`AGENTS.md`](../../../AGENTS.md), [master instructions](../../master/MASTER_PROJECT_INSTRUCTIONS.md) | Scope and governance | Follow current repository instructions and source-conflict rules |
| [Master source register](../../master/MASTER_SOURCE_REGISTER.md) | Source provenance and proposed hierarchy | Hierarchy is pending owner confirmation |
| [Handbook verification](../../phase-001-understand/HANDBOOK_VERIFICATION.md) | Owner-confirmed source identity, hash, inspection limits | Handbook PDF remains external; visual rendering NOT_RUN |
| [Requirements register](../../phase-001-understand/REQUIREMENTS_REGISTER.md) | Handbook-derived product/FR/NFR/scope summaries | Requirements and architecture are source proposals; do not treat as individually approved |
| [Dependency register](../../phase-001-understand/DEPENDENCY_REGISTER.md) | Current DEP-001–DEP-014 states | This task may not close or reclassify any dependency |
| [Phase 002 entry criteria](../../phase-001-understand/PHASE_002_ENTRY_CRITERIA.md) and [input register](../../phase-001-understand/PHASE_002_INPUT_REGISTER.md) | Formal gate and evidence readiness | Formal entry NO-GO; unmet criteria remain binding |
| [Requirements conflict register](../../phase-001-understand/REQUIREMENTS_CONFLICT_REGISTER.md) | Current HRC conflicts | Preserve all conflicts; do not resolve them in the PRD |
| [Project charter](../../phase-001-understand/PROJECT_CHARTER.md), [founder problem record](../../phase-001-understand/problem-definition/FOUNDER_PROBLEM_RECORD.md) | Existing purpose and problem evidence state | Charter has draft status; founder problem remains unestablished |
| [User personas](../../phase-001-understand/USER_PERSONAS.md), [user needs](../../phase-001-understand/USER_NEEDS_MATRIX.md), [positioning](../../phase-001-understand/PRODUCT_POSITIONING.md), [value proposition](../../phase-001-understand/VALUE_PROPOSITION.md) | Hypothetical users/needs/value propositions | Hypotheses only; no validated participants or demand |
| [Project overview](../../master/PROJECT_OVERVIEW.md), [project status](../../master/PROJECT_STATUS.md), [technology stack](../../master/TECHNOLOGY_STACK.md) | Identity and project state | Name is provisional; stack is proposed, not approved |
| [Part B Section 1](../PART_B_SECTION_01_PRODUCT_FOUNDATION.md), [Section 3](../PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md), [Section 4](../PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md), [Section 5](../PART_B_SECTION_05_P0_MVP_SCOPE.md), [Section 6](../PART_B_SECTION_06_P1_OPTIONAL_SCOPE.md), [Section 7](../PART_B_SECTION_07_P2_FUTURE_SCOPE_AND_EXCLUSIONS.md), [Section 8](../PART_B_SECTION_08_USER_STORIES_AND_USE_CASES.md), [Section 9](../PART_B_SECTION_09_CONSTRAINTS_ASSUMPTIONS_AND_CONFLICTS.md), [Part A Section 2](../PART_A_SECTION_02_PHASE_002_DESCRIPTION.md), [Section 3](../PART_A_SECTION_03_OBJECTIVES_AND_STRATEGIC_VALUE.md), [Section 4](../PART_A_SECTION_04_LIFECYCLE_RELATIONSHIPS_AND_BOUNDARIES.md), and [Section 5](../PART_A_SECTION_05_EXPECTED_OUTCOMES_AND_DELIVERABLES.md) | Current conditional planning inputs | Drafts, not approved requirements or complete phase baseline |
| [Documentation standards](../../master/DOCUMENTATION_STANDARDS.md), [evidence policy](../../master/CODEX_EVIDENCE_POLICY.md), [contribution guidance](../../../CONTRIBUTING.md), [security policy](../../../SECURITY.md) | PRD format, evidence, Git, security requirements | Subject to higher-authority owner-approved requirements and source reconciliation |

The Handbook PDF path and SHA are recorded in the verification record. If the source is actually available to the executing Codex session, verify it against the recorded hash before citing direct inspection; do not copy the PDF into the repository. If unavailable, rely on repository summaries and state that limitation.

## 08. Dependencies and prerequisites

Conditional document drafting is authorized. Formal phase entry is not. Before execution, confirm repository path, working-tree state, and current instructions. Do not overwrite unrelated or user-authored changes.

Relevant open/partial dependencies include DEP-002 formal Phase 000 acceptance; DEP-003 exact competition rules; DEP-004 persistent environment and compatibility; DEP-005 Git/account verification; DEP-006 project settings; DEP-007 GitHub Projects; DEP-008 provisional brand clearance; DEP-010 art rights/accessibility; DEP-011 remaining source/content consistency; DEP-012 historical evidence; and DEP-014 founder problem input. DEP-001 source identity/authority and DEP-013 administrative crosswalk are resolved/approved only within their recorded scopes; DEP-009 MIT intent is scoped to original owner-authored software. Consult the live dependency register rather than assuming these summaries supersede it.

Missing founder input does not block drafting a hypothesis-qualified PRD, but it prevents claiming a validated founder problem or user value. Do not invent a substitute or convert synthetic W-01 into a founder workflow.

## 09. Expected outputs

Primary output upon later task execution:

- `docs/phase-002-plan/PRD.md` — draft product requirements document, explicitly marked conditional, evidence-qualified, unapproved, and not an MVP freeze.

Supporting updates upon later execution:

- `docs/phase-002-plan/README.md` — record MNR-004.01 artifact status accurately.
- `docs/master/DOCUMENTATION_INDEX.md` — add a link/status note if appropriate.
- `evidence/CODEX_USAGE_LOG.md` — record actual tools, model/effort exposure, changed files, validations, and limitations.

This current task produces only this implementation strategy document and its navigation/evidence updates. It does not create the PRD itself.

## 10. Complete step-by-step implementation strategy

1. Read the current `AGENTS.md`, master instructions, documentation/evidence standards, security policy, and contribution/Git rules.
2. Check `git status --short`, current branch, and `git rev-parse HEAD`. Preserve all existing changes; do not stage or discard them.
3. Confirm formal Phase 002 entry remains NOT MET in the canonical register; keep this work in conditional planning mode.
4. Inspect the current Handbook verification, requirements register, source register, owner decision record, dependencies, phase entry criteria, and HRC register.
5. Inspect the existing charter, founder problem record, user research artifacts, product positioning/value proposition, and existing Part A/Part B drafts. Note paths that are missing or have pending/incomplete status.
6. Build a short source-to-PRD outline. For each product statement, classify it as owner-approved identity/decision, Handbook-derived proposal, repository-recorded evidence, hypothesis, or unresolved conflict.
7. Draft the PRD using a product-level structure. Preserve the MANORAX provisional name and scoped owner decisions. State founder problem, user demand, feasibility, safety, market value, and productivity as unknown/unvalidated where applicable.
8. Summarize, but do not freeze, candidate P0/P1/P2 scope. Cite the separate 23-row versus 45-row inventory conflict and open REC/HRC topics. Avoid unsupported dates, estimates, targets, and commercial claims.
9. Keep detail at product level. Link to the distinct FR namespaces, NFR, candidate user stories/use cases, and existing scope sources; do not silently remap IDs or duplicate a canonical requirement specification.
10. Record assumptions, constraints, dependencies, risks, open decisions, success-measurement approach, source references, and the explicit approval state.
11. Save only the planned PRD and the explicitly listed tracker/index/evidence updates. Do not edit architecture, dependency, Phase 000/001, canonical HRC, or owner-decision records.
12. Review all claims against source records; mark unsupported material as a hypothesis or omit it. Check the full diff for accidental scope expansion.
13. Validate relative Markdown links, whitespace (`git diff --check`), and required status phrases. Do not run application tests for a documentation-only task.
14. Append a contemporaneous Codex usage entry with actual tools/model/effort exposure and validation. State `NOT_RUN` for tests and `NOT_VERIFIED`/`PENDING` for unsupported claims.
15. Report artifact paths, validation commands/results, open limitations, current approval state, and the next gated review. Stop after MNR-004.01; do not begin MNR-004.02 or MNR-004.03.

## 11. Windows and Antigravity execution procedure

1. Open the existing `M:\SpringBoot\Project\manorax` workspace in the owner-provided Antigravity IDE; verify the root and active branch in the integrated terminal.
2. Review current file changes and open relevant source records before editing. Keep the PRD work in the existing repository; do not create another checkout or install an IDE/plugin.
3. Use the OpenAI Codex Plugin only if available and already configured. If the plugin/model/settings are not visible, record them as unknown/not exposed; do not infer them from the CLI or repository files.
4. Work in PowerShell and use the repository’s existing paths. Do not inspect credentials, browser profiles, private configuration, or secret-bearing files.
5. Review the PRD and exact diff in the IDE before presenting the result for owner review. No automatic stage/commit/push action is part of the procedure.

If Antigravity or its Codex integration is unavailable, stop and report the missing prerequisite; do not install or substitute another IDE/tool without authorization.

## 12. Repository files and directory structure

Proposed task output structure (verify current paths before creating files):

```text
docs/
  phase-002-plan/
    README.md
    PRD.md                                      # create during MNR-004.01 execution
    individual-tasks/
      MNR_004_01_PRD_TASK_PLAN.md               # this strategy
  master/
    DOCUMENTATION_INDEX.md
    CODEX_EVIDENCE_POLICY.md
  phase-001-understand/
    HANDBOOK_VERIFICATION.md                   # source identity/status reference
    REQUIREMENTS_REGISTER.md                   # source-derived requirement summaries
    DEPENDENCY_REGISTER.md                      # canonical dependency states
    REQUIREMENTS_CONFLICT_REGISTER.md            # canonical HRC records
evidence/
  CODEX_USAGE_LOG.md                            # append actual execution record
```

Do not create empty canonical SRS, backlog, acceptance, or traceability documents as part of this task. Link to existing records and record future artifact needs in the relevant planning sections.

## 13. Commands and technical procedures

Commands are examples for the later documentation task; run only relevant, read-only inspection and documentation validation:

```powershell
Set-Location 'M:\SpringBoot\Project\manorax'
git status --short
git branch --show-current
git rev-parse HEAD
rg --files docs/phase-001-understand docs/phase-002-plan docs/master
rg -n 'DEP-014|P2E-015|FR-01|FR-001|OWNER_APPROVAL_REQUIRED|NOT MET' `
  docs/phase-001-understand docs/phase-002-plan docs/master
git diff --check
```

Review new/untracked files directly; ordinary `git diff --check` does not include untracked files unless staged. A non-mutating PowerShell or equivalent link-check script may check Markdown-relative targets, including the new PRD. Do not use commands that stage, commit, push, install, download, or modify external services.

## 14. Documentation template and example structure

Proposed `PRD.md` outline:

1. Document control, status, owner, version/revision history, and approval record.
2. Purpose, intended audience, and scope of the PRD.
3. Source authority, provenance, terminology, and evidence-status legend.
4. Product summary, provisional identity, and product definition.
5. Problem statement and evidence (separating fact, owner statement, hypothesis, and unknown).
6. Intended user groups, user needs, and known limitations of persona/research inputs.
7. Product vision, mission, objectives, and principles (all proposed unless approved).
8. Proposed value proposition and unvalidated benefit hypotheses.
9. Product boundaries, candidate P0/P1/P2 scope, exclusions, and unresolved inventory conflict.
10. High-level user journey and intended outcomes.
11. Product success measures: definitions and measurement methods; targets/baselines TBD absent evidence.
12. Product-level functional and quality requirements references (link to source registers, do not replace SRS).
13. Constraints, assumptions, dependencies, and risks with canonical links.
14. Release/operating context and external constraints, including competition status limitations.
15. Open questions, source conflicts, owner decisions required, and traceability.
16. Approval/review state and change history.

Example status wording: **“Problem validation: NOT ESTABLISHED (DEP-014 open). The following problem statement is a product hypothesis for review, not a participant finding.”** Do not use invented quotations or unsupported numeric claims.

## 15. Codex capability selection

For later MNR-004.01 execution, use repository search/read to locate evidence and policy; structured source comparison to preserve authority/status; document drafting/editing for one PRD; and link/whitespace consistency checks. Browser automation, web research, code generation, package installation, external project management, and autonomous actions are unnecessary for the bounded repository PRD draft unless the owner separately authorizes a specific research task.

## 16. Model and reasoning-effort recommendations

Use the least sufficient available model and effort. A medium effort is a reasonable starting recommendation for reconciling multiple source records and drafting an evidence-qualified PRD; reduce it for routine formatting if the task remains straightforward, and increase only if actual source conflicts require complex analysis. This is a recommendation, not execution evidence. Record the actual model identifier and effort only if the interface exposes them; otherwise use `unknown` or `not exposed`.

## 17. Validation and acceptance criteria

### Acceptance criteria for the later PRD task

- The PRD exists at the approved repository path and is labeled `DRAFT` / owner review pending.
- Product identity accurately reflects provisional MANORAX status and scoped owner decisions.
- Problem and value statements distinguish source facts, owner statements, hypotheses, and unknowns; no founder problem or user validation is invented.
- User segments/personas are clearly marked hypothetical when sourced only from planning records.
- Objectives and high-level scope align with current records without freezing or approving P0/P1/P2.
- The 23-item and 45-row candidate inventory mismatch and unresolved functional coverage topics are visible or linked.
- Success metrics include definitions/methods where possible, and no unsupported baseline, target, time saving, market size, score, or schedule is stated as fact.
- Handbook FR/NFR IDs, supplied FR IDs, HRC IDs, MNR labels, and BASE labels remain distinct and source-qualified.
- Assumptions, dependencies, risks, exclusions, unresolved decisions, authority limits, and approval status are explicit and link to canonical registers.
- Product requirements remain separate from architecture, detailed SRS wording, implementation, and test results.
- Relative links resolve; Markdown whitespace checks pass; no sensitive data or fabricated evidence is introduced.
- Tracker, index, and usage log accurately reflect the PRD’s draft status and actual validation.

### Validation process

1. Run `git diff --check` and inspect new/untracked documents for trailing whitespace.
2. Check relative Markdown links from the PRD and changed navigation/evidence files.
3. Compare PRD claims with canonical sources and verify all listed requirement/dependency/conflict IDs exist.
4. Review the full diff for altered existing decisions, unsupported claims, duplicated requirements, or scope expansion.
5. Do not run application tests or claim implementation validation; this task is documentation-only.
6. Present the draft and validation report for owner review. Passing documentation checks is not requirements approval.

## 18. Evidence collection strategy

On actual execution, append an evidence-log entry containing task/phase/date/timezone, prompt reference, inspected source paths/revision, changed files, actual tools/model/effort (or unknown/not exposed), rationale, commands and results, Markdown link/whitespace outcomes, `NOT_RUN` application tests, remaining risks and limitations, and genuine commit SHA only if separately authorized and created. Preserve sanitized evidence only; do not copy private user research, the external Handbook PDF, credentials, session data, or raw browser artifacts into Git.

No actual MNR-004.01 execution evidence is created by preparing this plan. The current activity’s own evidence is recorded separately in the Codex usage log.

## 19. Risks, defects, and troubleshooting

| Risk / condition | Response |
|---|---|
| Founder problem absent (DEP-014) | Keep problem and value as hypotheses; do not substitute synthetic W-01 or request participant activity through the PRD task |
| Handbook PDF unavailable to execution session | Use owner-confirmed verification and repository register, clearly state direct PDF inspection was not performed |
| Source hierarchy pending confirmation | Cite conflicting sources and preserve HRC; do not impose precedence |
| Distinct FR namespaces and incomplete mappings | Link both schemes and label candidate mappings; do not renumber or claim equivalence |
| Conflicting 23-row/45-row MVP inventories | Keep both and defer prioritization/freeze |
| Stale attachment claims or planning statuses | Re-check canonical records at task execution time |
| Unsupported benefit/metric or competition statement | Remove, qualify as hypothesis, or identify required evidence |
| Existing working-tree changes | Preserve them; limit edits and inspect exact diff |
| Missing Antigravity/Codex integration | Stop and report; do not install or substitute tools |
| Markdown checks pass but claims remain wrong | Perform substantive source/status review; link checks do not prove requirement accuracy |

## 20. Git commit and human review strategy

The task is complete for review when its draft artifact and actual evidence are available. The owner reviews the specific PRD and supporting diff. An approval must identify the exact baseline/version and decision; silence, document existence, or a passing link check does not approve requirements or freeze scope.

No commit, push, merge, or external publication is included. If later requested, stage only reviewed files, inspect staged paths/content, run relevant documentation checks, and perform only the explicitly authorized Git operation. Never commit automatically.

## 21. Definition of done and updated phase tracker

### MNR-004.01 draft task completion

- PRD draft satisfies the acceptance criteria above and is explicitly unapproved.
- Source/requirement traceability and all material known conflicts are linked and correctly classified.
- No unsupported founder, user, market, competition, feasibility, safety, performance, or productivity claim remains.
- Actual validation and limitations are recorded; tests not run are stated as such.
- Evidence log and Phase 002 tracker describe the actual outcome; no canonical dependency/Phase 000/001 record is changed.
- Human review is requested for the concrete draft; outstanding decisions remain explicit.

Completion of this task does not complete MNR-004, Part B, Phase 002, or authorize MNR-004.02, formal Phase 003, or implementation.

### Tracker state for this strategy

| Item | State after this planning activity |
|---|---|
| MNR-004.01 task strategy | Draft prepared for conditional review |
| `PRD.md` implementation | Not performed; not created by this task |
| MNR-004.01 validation | Not run; proposed process recorded above |
| Requirement/PRD approval | Pending; not authorized by this plan |
| Formal Phase 002 entry | NOT MET / NO-GO |
| Other MNR tasks | Not started by this task |

## 22. Final complete copy-paste Codex prompt

```text
Task: Execute the conditionally authorized documentation task MNR-004.01 — prepare a draft Product Requirements Document (PRD) for MANORAX.

Repository: M:\SpringBoot\Project\manorax
Primary output: docs/phase-002-plan/PRD.md
Planning strategy: docs/phase-002-plan/individual-tasks/MNR_004_01_PRD_TASK_PLAN.md

AUTHORITY AND STATUS
- Read AGENTS.md, docs/master/MASTER_PROJECT_INSTRUCTIONS.md, docs/master/MASTER_SOURCE_REGISTER.md, docs/master/DOCUMENTATION_STANDARDS.md, docs/master/CODEX_EVIDENCE_POLICY.md, SECURITY.md, and CONTRIBUTING.md before editing.
- Conditional Phase 002 planning is authorized, but formal Phase 002 entry remains NOT MET / NO-GO. Phase 000 and Phase 001 gates and their unresolved dependencies remain in force.
- MNR-004.01 is an owner-supplied administrative subdivision of MNR-004, not an original Handbook task ID or independently verified Handbook acceptance criterion.
- The owner confirmed the complete Handbook V3.0 PDF authoritative on 2026-12-14. Its SHA-256, source location, inspection scope, and limitations are in docs/phase-001-understand/HANDBOOK_VERIFICATION.md. The PDF is outside the repository. If you actually access it, verify its hash against that record before citing direct inspection; do not copy it into Git. If unavailable, rely on the current requirements register and state that direct PDF review was not performed in this execution.
- Use canonical repository registers for current dependency, conflict, phase-gate, and evidence status. Recheck them at execution time.

TASK
Prepare one product-level PRD draft at docs/phase-002-plan/PRD.md. Before editing, inspect the current worktree, branch, HEAD, and all relevant sources. Preserve all existing user changes. Do not overwrite or revert unrelated changes.

The PRD should include document control/approval state; purpose and scope; source authority and terminology; product summary/definition; evidence-qualified problem statement; intended users and needs; proposed vision, mission, objectives, and principles; value proposition as a hypothesis; high-level user journey; candidate product scope and non-goals; success-measure definitions/methods; constraints, assumptions, dependencies, and risks; release/operating context; open decisions; traceability; and revision/approval history. Keep the PRD product-level. Link to detailed requirements, scope, story/use-case, risk, dependency, and conflict records instead of duplicating them.

EVIDENCE AND REQUIREMENTS BOUNDARIES
- Founder problem/personal workflow is not established; DEP-014 remains open. Do not invent a founder task, participant, quotation, user need, frequency, baseline, or motivation. Mark the problem as a hypothesis and explain what evidence is missing.
- Existing personas, user research, positioning, and value proposition may be cited only at their recorded hypothetical/unvalidated status.
- Product capabilities are planned, not implemented. Do not claim product behavior, feasibility, safety, usability, market demand, commercial value, or measured savings.
- MANORAX remains provisional. MIT owner intent applies only to original owner-authored software contributions. No legal clearance, brand ownership, third-party rights, or publication approval is implied.
- Python 3.14.7 is a candidate target, not final compatibility approval or installation authorization. Do not establish architecture, dependency versions, APIs, database schemas, performance commitments, or implementation details in the PRD.
- Preserve the owner-supplied FR-001–FR-012 namespace separately from Handbook FR-01–FR-12 and NFR-01–NFR-07. Do not renumber, infer equivalence, or silently resolve HRC conflicts.
- Preserve the 23-row supplied MVP proposal versus the repository’s 45-row inventory as unreconciled. P0/P1/P2 are candidates; do not freeze or approve scope. Identify workflow management, archival, basic import, structured extraction, and other unresolved REC/HRC topics.
- DEP-003 competition rules/edition remain unverified. Do not claim eligibility, rubric compliance, score, or deadlines.
- Do not change canonical dependency, Phase 000/001 status, conflict, owner-decision, or formal entry records.

PROCEDURE
1. Inspect relevant sources, including the Part B Sections 1 and 3–9 drafts, current Phase 002 entry/input registers, Handbook requirements register, HRC register, dependencies, charter, founder problem record, user research/persona/need/positioning records, project identity/status, and this task strategy. Confirm actual status before using any statement.
2. Create/edit only docs/phase-002-plan/PRD.md and the narrowly necessary Phase 002 README, documentation index, and Codex usage-log entries. Do not create empty SRS/backlog/acceptance artifacts.
3. Label the PRD DRAFT / OWNER REVIEW PENDING; keep unsupported values UNKNOWN, NOT ESTABLISHED, NOT VERIFIED, or NOT RUN as appropriate.
4. Check source links and requirement identifiers against canonical records. Verify relative Markdown links and whitespace. Run git diff --check and inspect the full diff, including untracked files.
5. Do not run application tests for this documentation-only task. Record tests as NOT_RUN and distinguish Markdown checks from requirements approval.
6. Append an actual Codex usage-log entry with date/timezone, tools, model/effort if exposed (otherwise unknown/not exposed), changed files, commands/results, limitations, and no commit SHA unless a genuine separately authorized commit exists.
7. Report the PRD path, exact validation performed/results, changed files, limitations, and pending owner decisions. Stop after MNR-004.01; do not start MNR-004.02 or another task.

HUMAN APPROVAL AND PROHIBITED SIDE EFFECTS
- This prompt authorizes only conditional PRD documentation drafting within the repository. It does not approve final requirements, scope, source hierarchy, architecture, or phase progression.
- Do not contact participants or conduct research; do not install software, download dependencies, change system settings, access accounts, modify external services/GitHub Projects, publish/deploy, or inspect private browser/session/credential data.
- Do not stage, commit, push, merge, or publish. A separate explicit owner instruction is required for any Git publication operation.
- Present the concrete draft for owner review. Do not mark approved, frozen, validated, or complete beyond the evidence actually obtained.
```
