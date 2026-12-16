# MANORAX — GitHub Project Management Plan

**Document ID:** MANORAX-GPM-001
**Version:** 0.1.0-draft
**Status:** CONDITIONAL PLANNING — owner review pending
**Owner:** Manish
**Phase/task:** 002 / MNR-005.02
**Repository:** [kumarmanish562/manorax](https://github.com/kumarmanish562/manorax)
**Current Project URL/number:** NOT VERIFIED
**As of:** 2026-12-16

> This document records a read-only assessment and proposes future configuration. It does not create or change a GitHub Project, milestone, issue, label, field, view, iteration, or automation. No live Project was verified. Project access, milestones, and configuration remain unverified; DEP-007 remains BLOCKED. Formal Phase 002 entry is NOT MET / NO-GO.

## 1. Purpose and source authority

This document proposes how the approved MANORAX development backlog could be managed in GitHub Projects and GitHub Issues. The project board is intended for operational visibility; it does not replace approved requirements, source files, actual test results, evidence records, decision records, or phase handovers.

Use the owner-confirmed Handbook V3.0 and repository source/requirements registers as governed by the master instructions. The owner-approved MNR-001–MNR-030 values are project work-unit labels; fractional tracker IDs are organizational subdivisions under the accepted topic-level crosswalk. The original source register and actual task status remain authoritative for identifier provenance.

The current [PRODUCT_BACKLOG.md](../PRODUCT_BACKLOG.md) is a conditional draft. PRD, requirements, stories/use cases and MVP scope are not a formally approved execution baseline; `SRS.md` and `MVP_SCOPE.md` are absent. MNR-004.06 Gate B remains pending. This GPM draft does not authorize Phase 002 progression or implementation.

The MNR-005.02 task brief includes historical statements that conflict with current repository records. This document uses the actual dependency register: DEP-001 source authority is resolved; DEP-007 GitHub Projects remains BLOCKED; DEP-013 administrative MNR mapping is owner-approved; other dependency states remain as recorded in [DEPENDENCY_REGISTER.md](../../phase-001-understand/DEPENDENCY_REGISTER.md). No dependency is closed, waived, or reclassified by this document.

## 2. Actual local and remote baseline

### 2.1 Local repository baseline

At inspection, the repository was on `dev`, HEAD `eeea29fdd9bd0c7fbcd5ac8a4e19f76b22b3aa7a`. The worktree already contained modified and untracked planning artifacts from prior work; they were preserved. No files were staged by this task.

The MNR-005.01 backlog is available as a 0.1.0 conditional draft. Its proposed 30-day allocation and work-package estimates are not an approved schedule or verified remaining-work forecast. The MNR-004.06 scope decision remains pending.

### 2.2 Read-only GitHub repository check

The connected GitHub read-only API was used on 2026-12-16. It returned:

| Item | Observed result | Limit |
|---|---|---|
| Repository | `kumarmanish562/manorax` | Public repository metadata |
| Visibility/default branch | Public / `main` | Current metadata response |
| Issues and Projects features | Both enabled in repository metadata | Does not prove an actual Project exists or is accessible |
| Open issue count | 0 | Repository metadata |
| Issue endpoint, `state=all` | 10 rows returned; all 10 were pull requests, leaving 0 non-PR issues | Endpoint results filtered to exclude PR rows, as required |
| Pull requests | 10 returned; all were closed and merged | Separate pull-request listing |
| Labels | 10 returned | Names match the local dated register; no label changes performed |
| Milestones | Current list not verified | The connected GitHub tool rejected the milestone endpoint as not allowed; see historical note below |
| Project object, URL, number, owner, visibility | Not verified | No Project inventory was returned |
| Project fields, views, iterations, workflows, item associations | Not verified | No Project inventory or configuration was accessible |

The current API label names were `accessibility`, `bug`, `documentation`, `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question`, and `wontfix`. Preserve all existing labels. The older [milestone verification record](../../../evidence/000-setup/SET-011/MILESTONE_VERIFICATION.md) reports an empty milestone list from 2026-12-03; it is historical and does not establish the current milestone state.

Repository metadata reports `has_projects=true`; this means the Projects feature is enabled, not that a MANORAX Project object exists. The connector returned authenticated GitHub login `kumarmanish562`, matching the repository namespace, and repository permission `admin=true`. This does not verify interactive browser-session identity, Project-level permission, or permission to create/edit a Project.

### 2.3 Project-page inspection limitation

The GitHub connector available for this task did not expose Projects, fields, views, or milestones. The computer-use browser inventory reported its browser access host unavailable. A Chrome window was open, but the user stopped computer-use interaction with the physical Escape key while I was attempting to navigate to the Projects page. I stopped UI inspection at that point. No login or authentication dialog was automated. Consequently, the live Project inventory and all Project settings remain NOT VERIFIED.

## 3. SET-011 reconciliation

SET-011 remains BLOCKED at actual Project discovery/configuration and verification. The local setup package is prepared: [GITHUB_PROJECT_SETUP.md](../../phase-000-setup/GITHUB_PROJECT_SETUP.md), [project fields](../../phase-000-setup/PROJECT_FIELD_CONFIGURATION.md), [project views](../../phase-000-setup/PROJECT_VIEW_CONFIGURATION.md), [automation policy](../../phase-000-setup/PROJECT_AUTOMATION_POLICY.md), [label register](../../phase-000-setup/LABEL_REGISTER.md), [milestone register](../../phase-000-setup/MILESTONE_REGISTER.md), [issue policy](../../phase-000-setup/ISSUE_MANAGEMENT_POLICY.md), and [issue drafts](../../phase-000-setup/PHASE_000_ISSUE_DRAFTS.md).

Do not create a duplicate Project merely because SET-011 is open. First inspect all accessible owner/repository Projects, including closed/archived candidates where the interface supports it, and verify exact owner, title, URL/number, visibility, repository association, fields, views, workflows, and existing items. Reconcile the results with SET-011 and obtain the relevant remote authorization before changing anything.

## 4. Authentication and permissions

| Check | Result |
|---|---|
| Connected GitHub account | `kumarmanish562` (read-only account lookup) |
| Repository identity | Matches `kumarmanish562/manorax` |
| Repository permission response | `admin=true` in the connected repository metadata response |
| Interactive browser session | Not verified; UI inspection stopped before Project page access |
| GitHub Projects permission | Not verified |
| Permission to configure Project or milestones | Not established |
| Permission to publish issues or labels | Not granted by this document |

Do not place authentication information in evidence. If Project-level access is unavailable, keep configuration blocked and request the owner to perform or authorize the exact necessary action.

## 5. Backlog and duplicate reconciliation

The source inventory contains overlapping levels of work: 15 SET tasks, 26 Phase 001 task records, 12 Phase 002 task candidates, and 70 proposed Phase 003–009 work packages. These are not 123 independent issues. MNR-001–MNR-030 are owner-approved work-unit labels; fractional IDs are administrative subdivisions; WP-003-01 etc. are provisional work-package labels.

The latest read-only repository issue query returned no non-PR issue rows. The local register contains 15 proposed SET-001–SET-015 issue drafts, but there is no authorized issue-creation batch. Product requirements and MVP scope are not fully approved, the backlog schedule is not approved, and remote issue publication is a separate action.

For future approved work:

- Match existing issues by actual task identifier and title/body before proposing creation.
- Reuse exact matches; propose an update or relationship for partial/overlapping matches; preserve closed issues and inspect genuine completion evidence before reporting Done.
- Keep proposed/unapproved work in local draft records. Do not create issues for all future WPs by default.
- Prepare the exact title, full body, labels, milestone, Project association, dependencies, evidence/privacy review, and source task for every item in a future R2 batch.
- Do not close issues without evidence or equate a closed issue, merged PR, or closed milestone with phase acceptance.

**Approved issue batch:** none.
**Remote issue creations/updates:** none.
**Project item associations:** none.

## 6. Proposed Project identity and visibility

If the verified inventory finds no suitable Project, a single solo-development Project is the proposed direction:

| Property | Proposal | Approval/state |
|---|---|---|
| Title | `MANORAX — Development Lifecycle` | Proposed; not created |
| Description | Track source-linked planning, approved development tasks, validation, evidence and lifecycle handovers across phases 000–009 | Draft only |
| Owner | Verified repository owner only after Project inspection | Project owner unverified |
| Repository association | `kumarmanish562/manorax` | Not verified on a Project object |
| Visibility | Private is a prior recommendation | Requires explicit owner decision; not configured |
| Default view | Master Backlog | Proposed; not configured |
| Project count | One Project preferred for solo development | Reuse existing Project if suitable; prevent duplication |

Project visibility does not make public-repository issues private. Public issue bodies must contain no credentials, private user research, personal information, session data, or sensitive evidence.

## 7. Proposed milestones

The ten phase milestones below inherit the MNR-005.01 relative roadmap. Their targets are project-day proposals, not calendar dates or commitments. Existing milestone state is unverified; do not create duplicates.

| ID | Proposed title | Relative target | Candidate exit objective |
|---|---|---:|---|
| MS-000 | Phase 000 — Project Setup | Day 1 | Applicable setup prerequisites assessed and owner decision recorded |
| MS-001 | Phase 001 — Understand | Day 3 | Evidence-based understanding and feasibility assessment reviewed |
| MS-002 | Phase 002 — Plan | Day 5 | Planning artifacts reviewed; phase completion separately authorized |
| MS-003 | Phase 003 — Design | Day 8 | Authorized engineering contracts reviewed |
| MS-004 | Phase 004 — Build | Day 20 | Integrated MVP candidate with actual implementation evidence |
| MS-005 | Phase 005 — Test | Day 24 | Applicable validation assessed using actual results |
| MS-006 | Phase 006 — Review | Day 25 | Release candidate review and findings disposition |
| MS-007 | Phase 007 — Deploy | Day 27 | Reproducibly runnable release verified |
| MS-008 | Phase 008 — Automate | Day 28 | Engineering automation verified |
| MS-009 | Phase 009 — Final Submission | Day 30 | Applicable submission package prepared and authorized |

Do not configure calendar due dates until owner availability, actual project start/remaining schedule, and applicable competition requirements/deadline are verified and approved. Closing all milestone issues is not sufficient proof of phase completion.

## 8. Proposed label taxonomy

Preserve the ten observed labels. The local [label register](../../phase-000-setup/LABEL_REGISTER.md) proposes phase and work-type labels, but fields should carry lifecycle phase, product priority, execution urgency, evidence, and validation wherever practical. Avoid duplicate taxonomies and excessive labels. A future approved label set may use a concise `type:*` family only where it adds useful issue-list filtering and is not redundant with an approved Project field. Create or apply no labels under this task.

## 9. Proposed fields and status governance

Inspect actual fields and option values before proposing any additions or changes. Candidate lean fields:

| Field | Candidate values/use | Boundary |
|---|---|---|
| Status | Backlog, Ready, In Progress, In Review, Testing, Blocked, Done | Done requires applicable acceptance/evidence; do not auto-close on merge |
| Phase | 000–009 | One accountable phase per item; cross-phase dependencies stay separate |
| Product Priority | P0, P1, P2, N/A for governance/supporting work | P0 mapping remains unapproved until MVP scope decision |
| Execution Urgency | U0, U1, U2, U3 | Separate from product scope priority |
| Task ID | Original or approved administrative ID | Preserve SET/MNR provenance and provisional WP status |
| Evidence Status | Not Required, Planned, Missing, Captured, Verified, Blocked | Captured is not Verified |
| Validation Status | Not Run, Pending, Passed, Failed, Blocked, Not Applicable | Passed only from actual validation evidence |

Estimate, Remaining Effort, Iteration, Target Date, Requirement References, Task Type, and Evidence Reference are conditional/recommended additions after actual field inventory and owner review. Do not create every proposed field. Resolve the historical SET-011 `Priority` convention (P0/P1/P2/P3) against MNR-005.01’s separate Product Priority and Execution Urgency meanings before adding, renaming, or migrating any field.

### Status transition proposal

- Backlog → Ready only when scope, inputs, dependencies, acceptance, safety, required approval, estimate/bounded investigation, and evidence expectations are ready.
- Ready → In Progress only when actual work begins.
- In Progress → In Review when the work is submitted for review.
- In Review → Testing only when applicable review permits validation.
- Testing → Done only after required acceptance and evidence are assessed.
- Any active status → Blocked only for an actual blocking dependency.
- Blocked → the appropriate active state after the dependency is resolved; never automatically to Done.

## 10. Proposed Project views

The following are candidates from the task brief, not live views. Start with a small useful set and reuse existing views. Confirm current GitHub layout/filter capabilities before R3 authorization.

| View | Layout | Candidate purpose/filter |
|---|---|---|
| Master Backlog | Table | Approved work; group by Phase, sort by urgency then Task ID |
| Development Board | Board | Group by Status; keep Blocked visible |
| Lifecycle Roadmap | Roadmap | Use only approved iteration/date values; leave unapproved calendar targets empty |
| Phase 000 — Setup | Table | Show unresolved setup blockers and validation/evidence status |
| Evidence and Validation | Table | Track genuine evidence and actual validation status |
| Current Sprint | Board | Only when an iteration and capacity are approved |
| Mandatory MVP | Table | Only after approved P0 mapping/scope exists |
| Blocked Work | Table | Actual blocked items and dependency references |
| Testing and Defects | Board | Actual tests and verified defects; do not invent bugs |
| Release and Submission | Table | Phases 007–009 with approval/evidence state |
| Optional and Future | Table | P1/P2 proposals kept separate from mandatory work |

## 11. Iterations and dependency tracking

MNR-005.01 proposes six five-day iterations with 25 hours each, totaling 150 hours. The plan is unapproved and has unresolved capacity/remaining-work uncertainty. Do not create dated iterations now; first verify owner availability and approve a schedule. If the tool requires iteration configuration, record supported constraints and propose a supported alternative without changing the intended schedule silently.

Prefer actual native issue dependency links if available and approved; otherwise use clear `blocked by`/`blocks` references in issue bodies. Validate dependencies against actual issue identifiers and check for cycles. Categories include technical, environment, owner approval, verification, external, data, and resource dependencies. Keep unresolved DEP items visible. A solo developer may use one active implementation item as a starting WIP limit; do not imply multiple Codex conversations create independent human capacity.

## 12. Issue forms and automation

Six local issue forms exist: feature request, engineering task, bug report, testing task, documentation task, and evidence gap. They consistently request task ID, objective/scope, dependencies, acceptance/validation, and evidence/limitations. The engineering task template currently does not capture every proposed backlog field (for example product priority, urgency, estimate confidence, and Codex recommendation); this is a review observation, not authorization to change templates. The PR template requests actual testing, security, documentation, and Codex evidence.

Inspect current Project workflows before proposing any remote automation. Candidate safe behavior: default newly authorized items to Backlog; reflect actual start/review/testing only with evidence; record actual dependencies; and require a Done review against applicable acceptance. Never automatically set validation Passed or mark mandatory work Done solely because a PR merged or an issue closed. CI/reporting belongs to applicable engineering work and Phase 008; release publication requires separate authorization.

## 13. Privacy, security, and issue content

Public issues must contain only sanitized, task-relevant information. Never publish credentials, session/cookie data, private browser profiles, participant records, personal data, private logs/screenshots, or sensitive workflow inputs. Reference restricted evidence through approved safe references only. A private Project does not restrict visibility of issues in a public repository. Do not submit a test issue or PR without separate authorization.

## 14. Remote authorization gates

These proposed gates supplement the repository Git policy; they do not grant authorization:

| Gate | Separate decision scope | Current state |
|---|---|---|
| R1 | Exact Project reuse/create, visibility, milestones, labels, fields/options | Pending; existing Project/milestone state not verified |
| R2 | Exact issue creation/update batch, full bodies, labels/milestones/Project links/dependencies | No approved batch; zero current non-PR issues, local drafts remain unapproved |
| R3 | Exact item associations, field values, statuses, iterations, dependencies, views, automation | Pending; actual Project configuration not verified |
| Schedule approval | Calendar start/due dates, owner capacity, iterations | Pending; no approved schedule/deadline |

Before any remote operation, provide the actual existing state, exact target and operation, expected outcome, duplicate check, impact, privacy review, owner decision, and verification method. Stop if actual permissions differ from assumptions. Reinspect after partial/ambiguous failure; never blindly retry a create operation.

## 15. Exact remote change proposal status

No exact R1/R2/R3 change set is ready because the actual Project inventory/settings and current milestone list could not be verified, project-level access is unknown, and scope/schedule approvals are pending. No Project, milestone, issue, label, field, view, iteration, dependency, or automation is proposed for execution now. A future change proposal must list each object’s actual current state, create/update action, exact target, expected result, preservation/duplicate strategy, and read-back validation.

## 16. DEP-007 assessment

**DEP-007 remains BLOCKED.** The read-only repository API confirmed the public repository and labels, but no live Project object or access/configuration could be verified. Closure requires actual Project URL/number, verified owner and permission, visibility, repository association, required fields/views, approved issue references, milestone relationships, and owner acceptance. Project feature enablement alone is insufficient.

## 17. Evidence, validation, and handover

This document records actual inspection results and limitations. It does not claim Project configuration, remote change, issue publication, milestone creation, or validation of a live board. The MNR-005.02 evidence entry is in [CODEX_USAGE_LOG.md](../../../evidence/CODEX_USAGE_LOG.md). Actual account token/secrets are not recorded.

Future post-change verification should read back the Project identity/visibility/repository association; milestones; issue identifiers/status/labels/associations; field types/options; view layouts/filters; iteration values; dependency links; and enabled automation rules. Record returned IDs, URLs, actual state, errors, and sanitized evidence only after authorized changes.

MNR-005.03 should consume actual resulting management configuration only if later verified; otherwise carry forward the blockers, backlog uncertainty, unapproved schedule, evidence gaps, and DEP-007 status. This document does not execute the next task.

## 18. Task disposition

**MNR-005.02 disposition:** conditional configuration proposal prepared; review pending.
**Local documentation Gate B:** authorized and applied to the files listed in the approval request.
**Remote GitHub changes:** none; R1/R2/R3 remain separate and unapproved.
**Project/milestone configuration:** NOT VERIFIED.
**Issue publication:** none; no approved batch.
**DEP-007:** BLOCKED.
**Formal Phase 002 entry:** NOT MET / NO-GO.
**Commit/push:** none; separate Gate C/Gate D approval required.
