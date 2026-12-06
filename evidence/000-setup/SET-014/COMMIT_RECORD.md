# SET-014 Commit and Publication Record

**NOT_COMMITTED.** Current branch `main`, existing HEAD `42d8b99cedf8cb79c40be1048024749c39593634`. Stage count 0. No commit, push or remote setting change.

## Proposed next commit for explicit owner approval

Proposed message: `chore(setup): tighten repository hygiene and version probes`.

Exact initial commit allowlist:

- `.gitignore`
- `.gitattributes`
- `scripts/verify-environment.ps1`

These contain the reviewed local groundwork and corrections CA-01, CA-03 and CA-04. All three are currently untracked as complete files. Confirm the owner approves the full files, including their existing setup content, before staging. Repeat staged validation on those paths only. The existing README contains broad pre-existing work and is excluded. Audit documentation, prompts, evidence, local working guidelines, license decisions, draft brand artwork and all remaining setup paths are excluded from this minimal commit proposal.

## Publication

Existing target is public `https://github.com/kumarmanish562/manorax`, branch `main`. Live remote still points to the initial SHA. Publication review would require an actual approved commit reference, current branch comparison and separate push authorization. Reviewed notes about branch protection, the unknown license decision, private settings and future evidence remain open.

## Current continuation - 2026-12-05

The proposal above is a historical snapshot and must not be applied as a current staging instruction. Current branch is `dev` at `33e29ba66b0fc56dde368189e8e18b895d4faf76`; the worktree contains broad prior-task edits and untracked files, with zero staged paths. Current cached refs match local `dev`, but a live network read failed. No new SET-014 commit allowlist is prepared because the dirty worktree spans multiple tasks and user changes. No files were staged, committed or pushed by this continuation. Reassess any future commit using a fresh diff and explicit owner scope.
