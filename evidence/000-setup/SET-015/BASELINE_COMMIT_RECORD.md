# SET-015 Git Commit Record

- Local branch: `dev`, created from existing `main` without rewriting history.
- Commit: `136a0586a557ac7ef5a49a4337020db5357ef450`.
- Message: `chore(setup): establish Phase 000 project foundation on dev`.
- Scope: 264 exact paths listed in [PUBLICATION_MANIFEST.md](PUBLICATION_MANIFEST.md).
- The initial package commit excluded brand assets. On 2026-12-04 the owner authorized their separate provisional publication; this does not approve a logo selection, production use, or asset license.
- Existing `LICENSE` blob is inherited unchanged from the already-public initial commit. Its owner approval remains `OWNER_APPROVAL_REQUIRED`; no license selection is inferred.
- This local setup package commit is **not** a Phase 000 completion baseline. Phase 000 remains BLOCKED.
- `main` remains at `42d8b99cedf8cb79c40be1048024749c39593634` (`Initial commit`). No `prod` branch is created; it is reserved for an approved release.
- Commit validation: exact manifest path match, staged link/security scan, and `git diff --cached --check` passed before commit. Commit output recorded 264 files changed, 13,525 insertions and 2 deletions.
- Remote push/readback: pending. No force push, tag, merge, milestone closure, or deployment performed.

## Push attempt

- Command: `git push --set-upstream origin dev`.
- Result: FAILED before authentication. Git reported it could not read the GitHub HTTPS username because terminal prompts were disabled.
- No remote reference update was confirmed. Neither commit is recorded as published.
- Required continuation: authenticate with GitHub using the configured credential manager or approved SSH setup, then retry the same non-force push and verify `origin/dev`. Do not paste credentials into chat or evidence.


## Authorized follow-up publication commit

- Commit: `aab80982d614ccf8690a2066a77824eb648aa806` (`chore(brand): publish provisional review assets`) on local `dev`.
- Scope: the 17 owner-authorized provisional brand files and 14 related documentation/evidence updates; the manifest records the intended 281-path branch package.
- Validation: staged diff check passed; 516 relative Markdown links checked, 0 broken; asset hash and static checks are recorded in the SET-013 and session evidence.
- Push attempts after the owner reported authentication ready: HTTPS still failed because Git could not read an HTTPS username and no credential helper was configured; SSH failed host key verification. No remote ref update was confirmed. Commit remains local-only pending usable GitHub credential/host verification.

## Current reference reconciliation — 2026-12-05

This historical record describes the original `136a058...` setup-package commit and failed push attempts at that time. Later SET-007/008 dated 2026-12-04 public readback records `dev=33e29ba66b0fc56dde368189e8e18b895d4faf76`; local HEAD and cached `origin/dev` currently match it. Fresh live verification is unavailable. This SHA is not a formal Phase 000 baseline. Prior live `main=b054028...` conflicts with current local/cached `main=42d8b99...` and remains unresolved. No SET-015 continuation commit/push occurred.
