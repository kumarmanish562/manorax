# SET-014 Git History and Remote Verification

| Command or endpoint | Actual result |
| --- | --- |
| `git rev-parse --show-toplevel` / branch/show | Workspace root matched supplied authorized folder, branch main |
| `git rev-list --count HEAD` / `git log --all` | 1, Initial commit with author and committer timestamps 2026-12-03 13:01:44 +05:30 |
| `git rev-parse HEAD` / `git show --stat HEAD` | `42d8b99cedf8cb79c40be1048024749c39593634`, 2 files README.md and LICENSE, 23 insertions |
| `git fsck --strict --no-reflogs --no-dangling` | Exit 0 |
| `git log -1 --format='%G?'` | N, unsigned. Exit 0. Author name and email match local Git config, owner authorization/account ownership unverified |
| `git status --porcelain` / staged diff | Modified README plus 226 untracked initial paths, 0 staged. Tracked and staged whitespace checks exit 0 |
| `git rev-list --left-right --count HEAD...origin/main` | 0 / 0 for cached tracking ref, separately compared against live GitHub below |
| Unauthenticated public `git ls-remote --heads ... main` | Exit 0, exact HEAD SHA at refs/heads/main |
| REST repository and main tree/branch | 200 each, curl exit 0. Public `kumarmanish562/manorax`, main, existing description/topics, issues and Projects capability flags true. Tree contains only LICENSE and README.md, same SHA, untruncated |
| Public Actions workflow listing | HTTP 200, curl exit 0, 0 workflows |
| Public issues query | HTTP 200, curl exit 0, returned 0 issue/PR rows |
| Public branch settings | `protected=false` reported by branch API. Detailed protection endpoint HTTP 401 with curl transport exit 0 |
| Signed-in settings | GH CLI unavailable, authenticated identity, Projects association, rulesets, Actions policy, Dependabot, secret scanning and push protection unverified |

Remote reference was read without altering local Git refs. The public result is a point-in-time observation, not publication of the local setup. The SET-007 temporary scratch history is a separate repository. Public source: [GitHub repository](https://github.com/kumarmanish562/manorax).
