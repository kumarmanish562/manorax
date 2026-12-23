# BUILD-004 Implementation Evidence — Bounded Execution Orchestrator, Durable Jobs, Migration & Run APIs

- **Task:** `BUILD-004` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `757276e`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Files Created / Modified
- `manorax/db_models.py` (modified: `ApplicationJobModel`, `ExecutionReservationModel`)
- `manorax/database.py` (modified: `0.1.0` -> `0.2.0` additive migration)
- `manorax/store.py` (modified: atomic reservation/job acquisition, completion, conservative startup recovery, run/job queries)
- `manorax/api/config.py` (modified: `artifacts_dir`, `execution_timeout_seconds`, `max_queued_jobs`)
- `manorax/api/errors.py` (modified: `ExecutionBusyError` -> `409 EXECUTION_BUSY`)
- `manorax/api/services/worker_runner.py` (isolated subprocess entrypoint)
- `manorax/api/services/execution_worker.py` (bounded subprocess `ExecutionWorker` + Windows Job Object containment)
- `manorax/api/services/orchestrator.py` (`ApplicationOrchestrator`)
- `manorax/api/schemas/jobs.py`, `manorax/api/schemas/runs.py`
- `manorax/api/routers/jobs.py`, `manorax/api/routers/runs.py`
- `manorax/api/app.py` (modified: startup recovery, worker lifecycle, shutdown before `engine.dispose()`)
- `tests/test_api_health.py`, `tests/test_api_security.py`, `tests/test_api_workflows.py` (updated for `0.2.0` and `/api/v1/runs`)
- `tests/test_database_migration.py`, `tests/test_execution_worker.py`, `tests/test_application_orchestrator.py`, `tests/test_api_runs.py`
- `evidence/004-build/BUILD-004.md`

## Architecture & Corrections (`COR-003-02`, `COR-003-05`)
- **Migration (`0.1.0` -> `0.2.0`):** Additive creation of `application_jobs` and `execution_reservations` inside `engine.begin()`, preserving all 10 existing tables and data; rolls back on failure and rejects unsupported future versions.
- **Worker & Termination (`COR-003-02`):** `ExecutionWorker` runs `execute_workflow` in an isolated `subprocess.Popen` assigned to a Windows Job Object (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`), with `TerminateJobObject` + targeted `taskkill /F /T /PID` fallback on timeout/shutdown. Reservations are released only after confirmed OS process exit (`ORPHANED`), or locked as `ORPHANED_LOCKED` if termination cannot be confirmed.
- **Recovery & Boundaries:** Startup recovery marks `QUEUED` (unstarted) jobs `FAILED`/`ORPHANED` and `RUNNING` jobs `OUTCOME_UNKNOWN` (`ORPHANED_LOCKED` if PID alive, else `ORPHANED`), with zero automatic retries. `APPROVAL_REQUIRED` remains enforced for `v > 1`; Option B (`BUILD-007`), repair (`BUILD-005`), and verification/artifact APIs (`BUILD-006`) remain unimplemented.
