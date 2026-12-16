# MANORAX GitHub Issue Register

## Historical issue inventory — 2026-12-03

The public API query for `kumarmanish562/manorax` returned no open or closed issue rows and no next page on 2026-12-03. There were no verified issue numbers, issue URLs, project memberships, assigned milestones or issue Git references to register at that inspection. See [issue verification](../../evidence/000-setup/SET-011/ISSUE_VERIFICATION.md).

## Current read-only API inventory — 2026-12-16

Read-only GitHub API inspection on 2026-12-16 found the repository public with issues enabled. `GET /repos/kumarmanish562/manorax/issues?state=all&per_page=100` returned 10 rows; all 10 contained a `pull_request` object and were excluded from the issue count. The verified non-PR issue count from this response is **0**. The separate pull-request listing returned 10 pull requests, all closed and merged. Repository metadata reported zero open issues.

The current label query returned the same ten names in the local [label register](../phase-000-setup/LABEL_REGISTER.md): `accessibility`, `bug`, `documentation`, `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question`, and `wontfix`. No issue or label mutations were made.

The GitHub connector did not permit the milestones endpoint and did not expose the Projects inventory. The dated 2026-12-03 milestone record remains historical; the current milestone list, Project object, Project memberships, and issue-to-Project associations remain **NOT VERIFIED**. Recheck all remote state immediately before any separately approved write. See the [MNR-005.02 Project management proposal](../phase-002-plan/planning/GITHUB_PROJECT_MANAGEMENT.md).

## Local issue batch for owner approval

Phase 000 and the proposed Phase 000 milestone apply to all drafts. Proposed priority is unassigned pending prioritization. The statuses below are local mappings from task records. For live records add verified issue number, URL, title, phase, priority, project association, milestone, status, dependencies, evidence, actual validation, Git reference and limitations.

| Task ID | Proposed issue title | Source task status | Proposed board status | Evidence |
| --- | --- | --- | --- | --- |
| SET-001 | Finalize MANORAX Project Identity | PARTIALLY_VERIFIED | Blocked | EVD-000-001 |
| SET-002 | Verify Brand Availability | PARTIALLY_VERIFIED | Blocked | EVD-000-002 |
| SET-003 | Organize ChatGPT Project | PARTIALLY_VERIFIED | Blocked | EVD-000-003 |
| SET-004 | Configure Master Project Instructions | PARTIALLY_VERIFIED | Blocked | EVD-000-004 |
| SET-005 | Verify Master Handbook V3.0 | BLOCKED | Blocked | EVD-000-005 |
| SET-006 | Configure Windows Development Environment | IN_PROGRESS | In Progress | EVD-000-006 |
| SET-007 | Configure Git and GitHub | PARTIALLY_VERIFIED | Blocked | EVD-000-007 |
| SET-008 | Create Public GitHub Repository | PARTIALLY_VERIFIED | Blocked | EVD-000-008 |
| SET-009 | Initialize Repository Documentation | PARTIALLY_VERIFIED | Blocked | EVD-000-009 |
| SET-010 | Establish Codex Evidence Infrastructure | VERIFIED (infrastructure scope) | Done | EVD-000-010 |
| SET-011 | Create GitHub Project | BLOCKED (local deliverables prepared) | Blocked | EVD-000-011 |
| SET-012 | Verify Official Competition Requirements | PARTIALLY_VERIFIED | Blocked | EVD-000-012 |
| SET-013 | Create MANORAX Brand Assets | OWNER_APPROVAL_REQUIRED | Blocked | EVD-000-013 |
| SET-014 | Review Initial Files and Git History | PARTIALLY_VERIFIED | Blocked | EVD-000-014 |
| SET-015 | Complete Phase 000 Handover | PENDING | Blocked | Pending capture |

Review the [draft bodies](../phase-000-setup/PHASE_000_ISSUE_DRAFTS.md) and [dependencies](../phase-000-setup/TASK_DEPENDENCY_REGISTER.md) before authorizing publication. SET-010 maps to Done for its verified infrastructure scope only. Any eventual GitHub issue closure requires explicit authorization.
