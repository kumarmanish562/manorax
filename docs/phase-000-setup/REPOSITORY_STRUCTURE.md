# SET-008 Repository Structure Review

The existing local setup tree is being prepared in the current workspace. Only the existing tracked `README.md` and `LICENSE` are in the initial commit; setup files currently in the working tree are untracked. No broad staging or publication occurred.

## Present local setup areas

- `docs/master/` — project governance and source records.
- `docs/decisions/` — ADR-0001 and the SET-008 license decision record.
- `docs/phase-000-setup/` — setup task records.
- `evidence/000-setup/` — SET-001 through SET-008 evidence records.
- `evidence/EVIDENCE_INDEX.md` — evidence register.
- `scripts/` — setup/environment verification script(s).
- `.github/` — no GitHub issue templates or workflows were verified in the current listing.
- `assets/brand/` and future phase folders — no application/brand asset scaffold added in this task.

The complete directory structure and documentation baseline belong to SET-009 and SET-010. No frontend, backend, extension, production database, or production workflow implementation was added.


## Current review (2026-12-04)

282 tracked paths inspected, plus prior uncommitted changes preserved. Root setup policies and safe comment-only .env.example exist; docs/master, decisions, phases 000?009, evidence and scripts are present. .github/ISSUE_TEMPLATE exists; .github/workflows absent. No CI workflow created. Future phase folders are planned documentation, not completed work. Existing .gitattributes preserved. Added session-storage*.json and session_storage*.json to .gitignore after representative check exposed missing protection.

See [current EVD-000-008 verification](../../evidence/000-setup/SET-008/REPOSITORY_VERIFICATION.md) and its dated JSON capture for actual results. Earlier sections are historical observations.
