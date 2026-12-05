# SET-012 Verification Record

| Check | Result | Actual basis |
| --- | --- | --- |
| Official candidate page | PASS | Organizer announcement and official program page accessed. Short link HTTP 302/302/200, curl exit 0 |
| Exact edition and current rules | NOT_VERIFIED | The accessible candidate page and owner brief have no direct matching edition or rules packet |
| Eligibility and contest dates | PARTIAL | Candidate program FAQ inspected. Owner-specific and separate contest details not confirmed |
| Owner rubric and three deliverables | PASS for preservation | §3 source cross-check, rubric totals 100. Official weights and artifact status pending |
| Codex and Antigravity | PARTIAL | Candidate program describes working with Codex. Integration and formal evidence remain unresolved |
| Compliance and submission | BLOCKED | Rulebook, portal, accepted files, timings, format and working product readiness unresolved |
| Live GitHub Project | NOT_RUN | SET-011 access dependency remains open |
| Local links, IDs, source boundaries and Git | PASS for local scope | Python exit 0, 140 local links resolved in 31 scoped files. 21 unique evidence IDs and 12 unique source IDs, 14 CMP rows and 10 phases. Expected status checks passed |

Prompt capture compared equal to the supplied payload, including its unfinished last line. The targeted local scan found zero tested credential or private-path patterns. No scoped file outside the verbatim prompt had trailing whitespace. `git diff --check` and `git rev-parse HEAD` exited 0. Staged count was zero, with existing HEAD `42d8b99cedf8cb79c40be1048024749c39593634`. Link validation covers local paths. External URLs in the discovery log were checked separately as recorded and heading anchors were outside the local check.


## Local revalidation ? 2026-12-05 (Asia/Calcutta)

Required scoped paths: 38 present; missing: 0. Scoped Markdown local links: 191 resolved, 0 broken. CMP-T matrix: 20 unique expected rows. Source register: 14 unique expected CRS rows. Owner rubric arithmetic: 100/100. Actual model gpt-6.1-sol; reasoning effort NOT_EXPOSED.

Git commands: `git diff --check` exit 0 (line-ending warnings only); `git rev-parse HEAD` exit 0 (33e29ba66b0fc56dde368189e8e18b895d4faf76); `git branch --show-current` exit 0 (dev); staged path count 0. See [current capture](competition-refresh-2026-12-04.json). This local revalidation does not resolve official contest evidence gaps.
