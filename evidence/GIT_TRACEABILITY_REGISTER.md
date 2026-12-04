# Git Traceability Register

Only the active repository’s actual Git history is treated as MANORAX production history. Local uncommitted evidence and temporary isolated test commits are not published project commits.

| Task/evidence | Commit | Branch | Message | Changed files | Validation / publication status |
| --- | --- | --- | --- | --- | --- |
| Initial repository history; predates SET-001–010 evidence | `42d8b99cedf8cb79c40be1048024749c39593634` | `main` / `origin/main` | `Initial commit` | Existing tracked `README.md`, `LICENSE` (current committed tree) | `git log -1` verified locally; remote `main` ref matched in SET-008 read-only query; no new setup evidence is in this commit |
| SET-007 isolated smoke test | `b49b2a4a7a1599d802f6d3d4426e189fd0d1f6ad` | Temporary scratch repo only | `test(set-007): verify isolated git workflow` | Scratch-only `smoke.txt` | Recorded in EVD-000-007; temporary repository removed; explicitly NOT MANORAX production history |
| SET-001–010 evidence/documentation worktree | None | `main` | No commit | Working-tree README modification and untracked setup/docs/evidence/scripts | Uncommitted; no staged files at inspection; not published |
| SET-013 brand worktree / EVD-000-013 | None | `main` | No commit | Local `assets/brand/` and brand/evidence documentation | Owner review pending, initial HEAD unchanged |
| SET-014 / EVD-000-014 | None | `main` | NOT_COMMITTED | Five local corrections and audit records | Live public and local main match existing initial SHA. Staging and publication pending |

| SET-015 / EVD-000-015 | `136a0586a557ac7ef5a49a4337020db5357ef450` | `dev` | `chore(setup): establish Phase 000 project foundation on dev` | 264 paths listed in publication manifest; no unapproved brand assets | Local commit verified; push pending; not a Phase 000 baseline |
No commit was created during SET-010. Remote URL and authenticated owner are not repeated here; see EVD-000-008 limitations. Validate every referenced SHA before relying on it; the scratch SHA is historical record only.
