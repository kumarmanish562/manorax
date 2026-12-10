# Git Traceability Register

Earlier rows retain their original session/snapshot context. Current dated refresh sections supersede stale-state summaries without rewriting historical evidence.
Only the active repository’s actual Git history is treated as MANORAX production history. Local uncommitted evidence and temporary isolated test commits are not published project commits.

| Task/evidence | Commit | Branch | Message | Changed files | Validation / publication status |
| --- | --- | --- | --- | --- | --- |
| Initial repository history; predates SET-001–010 evidence | `42d8b99cedf8cb79c40be1048024749c39593634` | `main` / `origin/main` | `Initial commit` | Existing tracked `README.md`, `LICENSE` (current committed tree) | `git log -1` verified locally; remote `main` ref matched in SET-008 read-only query; no new setup evidence is in this commit |
| SET-007 isolated smoke test | `b49b2a4a7a1599d802f6d3d4426e189fd0d1f6ad` | Temporary scratch repo only | `test(set-007): verify isolated git workflow` | Scratch-only `smoke.txt` | Recorded in EVD-000-007; temporary repository removed; explicitly NOT MANORAX production history |
| SET-001–010 evidence/documentation worktree | None | `main` | No commit | Working-tree README modification and untracked setup/docs/evidence/scripts | Uncommitted; no staged files at inspection; not published |
| SET-013 brand worktree / EVD-000-013 | None | `main` | No commit | Local `assets/brand/` and brand/evidence documentation | Owner review pending, initial HEAD unchanged |
| SET-014 / EVD-000-014 | None | `main` | NOT_COMMITTED | Five local corrections and audit records | Live public and local main match existing initial SHA. Staging and publication pending |
| SET-014 current refresh / EVD-000-014 | None | `dev` | NOT_COMMITTED; zero staged paths | Local review, file inventory, status/evidence refresh | HEAD `33e29ba66b0fc56dde368189e8e18b895d4faf76`; cached `origin/dev` equals local. Fresh live read failed; no publication |

| SET-015 / EVD-000-015 | `136a0586a557ac7ef5a49a4337020db5357ef450` | `dev` | `chore(setup): establish Phase 000 project foundation on dev` | 264 paths listed in publication manifest; no unapproved brand assets | Local commit verified; push pending; not a Phase 000 baseline |
No commit was created during SET-010. Remote URL and authenticated owner are not repeated here; see EVD-000-008 limitations. Validate every referenced SHA before relying on it; the scratch SHA is historical record only.


## Current local traceability (2026-12-04)

| Task/source | Commit / branch | Actual scope and validation | Publication limits |
| --- | --- | --- | --- |
| Existing initial history | 42d8b99cedf8cb79c40be1048024749c39593634 | Local commit object verified; README/LICENSE in initial tree | Earlier matching main refs are historical; current main differs per SET-008 |
| Setup package | 136a0586a557ac7ef5a49a4337020db5357ef450 / dev history | Local object and changed-file list verified; setup artifacts, not acceptance of tasks/phases | Ancestor in current dev history; current dated readback source is SET-008 |
| Provisional brand package | aab80982d614ccf8690a2066a77824eb648aa806 / dev history | Local object and file list verified; owner allowed provisional publication, not final logo/license selection | See owner scope and SET-008 remote capture |
| Last committed local dev state | 33e29ba66b0fc56dde368189e8e18b895d4faf76 / dev | Local HEAD/object/file list verified; prior push-status documentation | Remote dev matched in prior SET-008 capture; no new network call here |
| Current SET-010 refresh | NONE / dev working tree | Current edits uncommitted; no staged files; actual changed paths in session record | No publication performed |

Scratch-only SHAs b49b2a4a7a1599d802f6d3d4426e189fd0d1f6ad and 61baf090b8af2def10865ee560b6fcdeef4d1d04 are not local MANORAX objects and remain source-record claims for isolated tests, not project history. Remote main b054028459facd4e4189d67c268ddd3d84b7096e is not a local object; validation is limited to the earlier public API record. GCM version build suffix 5c25c980e233961639704b4201a1e0e0e8a32326 is an upstream tool build, not a MANORAX Git reference. No invalid project SHA was silently accepted; exact object/query results are in [current capture](000-setup/SET-010/evidence-refresh-2026-12-04.json).

SET-013 asset publication reference: `aab80982d614ccf8690a2066a77824eb648aa806` (`chore(brand): publish provisional review assets`), verified from local Git history for `assets/brand`. Current review continuation on `dev` at `33e29ba66b0fc56dde368189e8e18b895d4faf76` is uncommitted, unstaged and has no new commit. No push performed.

SET-013 selected derivative continuation (2026-12-05): owner-authorized local asset changes remain unstaged/uncommitted on `dev`; HEAD `33e29ba66b0fc56dde368189e8e18b895d4faf76`. Earlier asset commit `aab80982d614ccf8690a2066a77824eb648aa806` is actual historical evidence. No commit/push in the current continuation.

## Current MNR-001 Phase 001 documentation publication (2026-12-10)

| Task/evidence | Commit | Branch | Message | Changed files | Validation / publication status |
|---|---|---|---|---:|---|
| MNR-001.01/.02/.03; EVD-001-001–004 | `7a2e622c1afbb4acfe6be5d666dbcd8f4f3bacbf` | `dev` | `docs(understand): document initial phase findings` | 31 documentation/evidence files | Local Conventional Commit created after review; relative Markdown links and credential-pattern scan passed; `git diff --cached --check` passed. Push to configured `origin/dev` was attempted with user authorization but failed because HTTPS credentials were unavailable (`gh auth status` exit 1; no credential helper configured; Git could not prompt). Remote update is unconfirmed. The commit records conditional findings only; Phase 000 remains blocked and Phase 001 remains planned/NO-GO. |
