# MANORAX Git Workflow

## Branching

- `main` is the stable, accepted branch.
- `dev` is the shared integration branch for ongoing work. Create it from `main`; merge reviewed task branches into `dev`.
- Use focused short-lived branches from `dev` for significant work: `feat/<name>`, `fix/<name>`, `docs/<topic>`, `test/<scope>`, `refactor/<component>`, `chore/<task>`, `ci/<workflow>`, or `security/<issue>`.
- Reserve `prod` for a validated, owner-approved production release after the applicable release phase. Do not create or use it for the current Phase 000 setup work.
- Keep changes scoped, review the diff, and run relevant validation before merging.
- Avoid destructive history rewriting. Do not push without explicit authorization.

## Local repository notes

The repository began on `main` with the existing initial commit. The project owner has now selected `main` + `dev`, reserving `prod` until a release. Create `dev` from the current `main` without rewriting history. Remote reachability and authentication must be verified at push time; branch protection is not verified.

## Solo workflow

For a task: inspect status → create a focused branch from `dev` if appropriate → edit → validate → inspect staged diff → commit meaningful work only when authorized → merge/push only with authorization. `dev` integrates work, `main` holds accepted stable work, and `prod` is reserved for an approved release.


## 2026-12-04 refresh

Existing dev branch is already created and matches remote dev at 33e29ba. Preserve owner-approved main+dev; prod remains reserved. No branches created in MANORAX during this refresh. Short-lived release/<version> branches may be proposed for approved release preparation.


Revised SET-007 review (2026-12-04): existing conventions preserved. No new production branch/commit/push. Any new scratch commit requires explicit approval under the revised owner brief. Existing main+dev approval remains applicable.
