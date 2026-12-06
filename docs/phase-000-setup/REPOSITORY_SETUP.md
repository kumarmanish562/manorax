# SET-008 Repository Setup Record

- Status: PARTIALLY_VERIFIED
- Evidence: EVD-000-008
- Review date: 2026-12-03
- Workspace: Existing Git working tree on `main`
- Strategy: Reuse and inspect the existing local repository and configured `origin`; do not initialize, recreate, reset, or replace either repository.

## Observed state

- `git rev-parse --is-inside-work-tree`: `true` (exit 0).
- `git branch --show-current`: `main`.
- `git log -1 --oneline --decorate`: `42d8b99 (HEAD -> main, origin/main, origin/HEAD) Initial commit`.
- Configured remote: `https://github.com/kumarmanish562/manorax.git` (fetch and push). No credential appears in the URL.
- Initial tracked files: `README.md`, `LICENSE`.
- Local setup documents, evidence and scripts are present as untracked files. They have not been staged or published.
- The SET-008 sandboxed `git ls-remote --heads origin` attempt failed to connect to `github.com:443` (exit 1). After approval for the read-only network query, it succeeded (exit 0) and returned `42d8b99cedf8cb79c40be1048024749c39593634 refs/heads/main`, matching the local commit.

The repository owner, public visibility, repository metadata, GitHub account authentication, administration permissions and security settings could not be independently confirmed: GitHub CLI is unavailable and the GitHub web inspection could not open the repository page. No repository creation or metadata modification was performed.

## Publication boundary

No files were staged, committed, pushed, or otherwise published during this task. The current tree includes untracked setup material and must receive a file-by-file sensitive-data review and owner publication authorization before any public commit. The existing remote is preserved pending owner confirmation of its identity and permissions.

## Deferred work

Detailed documentation remains in SET-009; complete evidence infrastructure remains in SET-010; GitHub Project configuration remains in SET-011. No production application scaffold was added.


## Current review (2026-12-04)

Reuse the existing repository without reinitialization. Public destination: https://github.com/kumarmanish562/manorax; owner login in public metadata kumarmanish562, authenticated account/admin rights unverified. Local dev and remote dev both 33e29ba66b0fc56dde368189e8e18b895d4faf76. Remote main b054028459facd4e4189d67c268ddd3d84b7096e differs; no pull/fetch/merge/reset performed. Existing history preserved, no creation/staging/commit/push. SET-007 authentication dependency still open.

See [current EVD-000-008 verification](../../evidence/000-setup/SET-008/REPOSITORY_VERIFICATION.md) and its dated JSON capture for actual results. Earlier sections are historical observations.
