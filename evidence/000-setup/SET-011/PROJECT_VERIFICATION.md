# SET-011 Project Verification Matrix

| Check | Result | Supporting observation |
| --- | --- | --- |
| PROJ-T01 GitHub authentication | BLOCKED | GitHub CLI missing and browser inventory rejected |
| PROJ-T02 Projects permissions | BLOCKED | Signed-in account unavailable |
| PROJ-T03 Project existence | NOT_VERIFIED | Owner and repository Project inventories unavailable |
| PROJ-T04 Project ownership | NOT_VERIFIED | Public repository namespace confirmed, Project owner unresolved |
| PROJ-T05 Project identity | NOT_VERIFIED | Draft title available, live title/number/URL/visibility unknown |
| PROJ-T06 Repository association | NOT_VERIFIED | Repository API confirms public visibility, Project link unverified |
| PROJ-T07 Status configuration | NOT_RUN | Proposed workflow available |
| PROJ-T08 Phase configuration | NOT_RUN | Ten proposed phase options |
| PROJ-T09 Priority configuration | NOT_RUN | P0–P3 proposed |
| PROJ-T10 Project views | NOT_VERIFIED | Five essential and six optional views documented |
| PROJ-T11 Known issue registration | OWNER_APPROVAL_REQUIRED | Public inventory 0 issues, 15 draft bodies, live writes pending |
| PROJ-T12 Repository labels | INCOMPLETE | Ten labels inventoried, changes unapproved |
| PROJ-T13 Milestone configuration | INCOMPLETE | Public check returned no rows, ten local proposals |
| PROJ-T14 Issue template validation | PASS | PyYAML 6.0.4 parsed six forms and config, local field checks passed |
| PROJ-T15 Dependency documentation | PASS | 15 rows recorded in local dependency register |
| PROJ-T16 Automation review | BLOCKED | Actual workflows unavailable, local policy prepared |
| PROJ-T17 Evidence traceability | INCOMPLETE | 20 unique registered evidence IDs, 10 required artifacts and 138 local link targets verified. Remote associations unverified |
| PROJ-T18 Handbook blocker | PASS | SET-005 remains BLOCKED and MNR-001 remains an indirect reference |
| PROJ-T19 Security and privacy review | PASS | Targeted local screen on 43 scoped files returned zero hits, content held for owner review before publication |
| PROJ-T20 SET-012 handover readiness | INCOMPLETE | Local handover records inputs, Phase 000 project setup remains blocked |

## Command and template checks

- `Get-Command gh` found no executable. Initial `python -c "import yaml"` exited 1 for missing PyYAML. `npm root -g` resolved to a PowerShell shim and was blocked by execution policy. No policy change was made.
- Approved PyYAML 6.0.4 installation into a temporary directory returned 0. YAML parse and form checks returned 0 for the six issue forms and configuration. Local checks covered types, identifiers, required flags, labels and descriptions against [GitHub issue form syntax](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms). GitHub-rendered forms remain unverified.
- Local Python and PowerShell verification exited 0. The code checked 15 unique approved IDs each in the register, draft set and dependency table, 10 proposed milestones, 20 unique evidence index IDs and all 10 required SET-011 artifacts. The PR template includes task/phase, related issue, scope, validation, documentation, security, Codex model/effort, limitations and review fields. The prompt payload matched the supplied text.
- The local scan resolved 138 Markdown link targets across 43 files and did not follow external URLs or validate anchors. The same scope produced zero hits for tested GitHub token, private-key, credential URL, header, private local path and email patterns. Review before approval is still required for the public issue drafts.
- `git diff --check` exited 0 for tracked changes. The scoped Python check found no trailing whitespace in changed Markdown/YAML, apart from excluding the verbatim prompt from whitespace checks. The index had zero staged files. Initial HEAD was preserved.
- GitHub REST endpoint observations and exits are in the [creation log](PROJECT_CREATION_LOG.md), [issue verification](ISSUE_VERIFICATION.md) and [milestone verification](MILESTONE_VERIFICATION.md).
