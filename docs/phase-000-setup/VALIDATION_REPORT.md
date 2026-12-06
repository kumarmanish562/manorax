# Phase 000 Validation Report

This report consolidates recorded checks and fresh SET-015 read-only checks. Historical outcomes are attributed to their cited records and are not represented as reruns.

| Scope | Actual result | Evidence / limits |
|---|---|---|
| Git state | Current branch `dev`; HEAD `33e29ba66b0fc56dde368189e8e18b895d4faf76`; cached `origin/dev` matches. Local/cached `main` remains `42d8b99cedf8cb79c40be1048024749c39593634`, conflicting with prior live `main=b054028...` | Current SET-015 capture; SET-007/008 public readback dated 2026-12-04; current live read unavailable |
| Git integrity | `git fsck --strict --no-reflogs --no-dangling` passed (exit 0) | Local object integrity only |
| Diff whitespace | Current `git diff --check` and cached equivalent passed (exit 0); Git emitted line-ending normalization warnings | SET-015 continuation; working tree contains previously existing uncommitted work as well as assessment edits |
| Runtime | `node --version` v24.21.0; `npm.cmd --version` 11.19.0; Python 3.14.7; Git 2.56.1.windows.2 | Fresh, version checks only; npm PowerShell shim was blocked by execution policy, `.cmd` succeeded |
| SQLite | Python SQLite 3.50.4; in-memory `select 6*7` returned 42 | Fresh, no app database |
| Environment gates | Docker CLI exists, daemon previously failed; WSL access denied; Playwright absent/not run; proposed Python packages absent | Historical SET-006/014 evidence; not rerun during SET-015 |
| Handbook | No named Handbook V3.0 file in repository inventory; SET-005 records it unavailable | Fresh filename search plus EVD-000-005; no unrelated personal stores searched |
| Remote | Fresh `git ls-remote --heads origin main` failed to connect to github.com:443 | Network restriction, not evidence of remote absence; earlier SET-014 read is historical |

Do not interpret local integrity, static checks, or the historic public-read snapshot as full environment, security, GitHub, or phase acceptance. Detailed historical checks: [validation summary](../../evidence/000-setup/PHASE_VALIDATION_SUMMARY.md).

SET-015 continuation (2026-12-05): Markdown relative-target scan covered 272 Markdown files and found 0 broken targets; this simple path scan does not validate anchors or external URLs. The supplied Prompt_002 attachment and copy have matching SHA-256 `B9C65FAABBE9B6505ACFDC544FE1059E9DFCBDCBE4F3D389E75929B0595AB9D1`. Current JSON evidence capture parsed successfully. No application tests were run; the assessment did not implement application functionality.
