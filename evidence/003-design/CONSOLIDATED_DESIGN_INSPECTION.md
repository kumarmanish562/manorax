# Phase 003 Consolidated Design & DES-008 Inspection Evidence

- **Date:** 2026-12-23
- **Branch / HEAD:** `feat/manorax-mvp` at `081dd0d` (base implementation `fecd79e`)
- **Workspace:** `M:/SpringBoot/Project/manorax`
- **OpenAI Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Inspection Commands Executed
- `git rev-parse --show-toplevel` -> `M:/SpringBoot/Project/manorax` (exit `0`)
- `git branch --show-current` -> `feat/manorax-mvp` (exit `0`)
- `git rev-parse --short HEAD` -> `081dd0d` (exit `0`)
- `git status --short` -> clean prior to DES-008 edits (exit `0`)
- `git log -5 --oneline` -> `081dd0d`, `fecd79e`, `979a051`, `20b20f0`, `91bbdaf` (exit `0`)
- `.\.venv\Scripts\python.exe -m pip check` -> `No broken requirements found.` (exit `0`)

## DES-008 Final Design Resolutions Applied
- `COR-003-01`: Terminal-delivered single-use `bootstrap_code` (`120s` TTL) -> in-memory `X-Manorax-Token` session (`8h` TTL) + `Cache-Control: no-store` (replaces HTML `<meta>` injection).
- `COR-003-02`: Bounded single-slot `subprocess.Popen` worker with Windows Job Object (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`) / `taskkill /F /T` termination confirmation before `OUTCOME_UNKNOWN`.
- `COR-003-03`: Persisted `execution_reservations` + request-bound `auth_token_digest` atomically consumed by `execute_workflow` inside `BEGIN IMMEDIATE` + mutual exclusion with `promote`/`rollback`.
- `COR-003-04`: Single-handle open + `fstat` + bounded read + SHA-256 verification serving exact validated bytes.
- `COR-003-05`: Additive `0.1.0` -> `0.2.0` SQLite migration for `application_jobs` and `execution_reservations` with `CHECK` constraints and partial unique index.

## Unresolved Governance Gates Preserved
`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, and `NTV-064` remain open and unwaived.
