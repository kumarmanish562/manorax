# Phase 000 Git References

| Scope | Actual reference | Status |
|---|---|---|
| Current local repository | Branch `dev`; HEAD `33e29ba66b0fc56dde368189e8e18b895d4faf76` | Local HEAD and cached `origin/dev` match; dated public readback on 2026-12-04 recorded same remote dev ref; current live read unavailable |
| SET-007 isolated smoke test | `b49b2a4a7a1599d802f6d3d4426e189fd0d1f6ad` | Scratch repository only; not MANORAX history |
| SET-001 through SET-015 | No new SET-015 commit in this refresh | Historical setup commit `136a0586a557ac7ef5a49a4337020db5357ef450` is not a phase completion baseline |
| Prior SET-015 publication | `136a0586a557ac7ef5a49a4337020db5357ef450` | `dev` | `chore(setup): establish Phase 000 project foundation on dev` | Historical publication record superseded by later dev updates |
| Prior live remote readback | `dev=33e29ba66b0fc56dde368189e8e18b895d4faf76`; `main=b054028...` | SET-007/008 dated 2026-12-04 evidence | `main` conflicts with current local/cached main at `42d8b99...`; current live query unavailable |
| Current comparison | Local `dev` equals cached `origin/dev`; no tags, no `prod`; current live `git ls-remote` failed to connect to github.com:443 | Cached refs are not fresh remote evidence |

Full history details: [central Git traceability](../GIT_TRACEABILITY_REGISTER.md) and SET-014 history evidence. Do not use the initial SHA as a setup baseline declaration.
