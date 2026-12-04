# Project Automation Policy

Actual GitHub workflows are unverified. Inspect the project's **Workflows** panel, including default workflows, rules, status destinations, filters and enabled state before changing it.

| Event | Proposed behaviour |
| --- | --- |
| Item added | Backlog as default for newly added untriaged work. Preserve explicit states |
| Issue reopened | Triage manually and restore the appropriate state |
| Issue closed | Review actual acceptance evidence before assigning Done |
| PR review or merge | Preserve human review of item state and evidence |
| Blocked dependency | Keep item visible with a dependency reference |
| Repository auto-add | Defer until scope and filters are approved |

Request approval for any changes, including adjustment of default issue-closed or PR-merged workflows that send items to Done. Read back enabled settings and record the observed configuration. Phase 008 owns production CI/CD.
