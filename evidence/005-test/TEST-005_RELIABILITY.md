# TEST-005 — Performance, Reliability, Bounded Execution, Interrupted Recovery and Persistence Testing

- **Task:** `TEST-005` (Phase 005 — Test)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `e5b134c` (`e5b134cb02b7a4c7b49b04d2cd5b32589fc8911e`)
- **Database Schema:** `0.2.0` (preserved; no schema changes)
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Merge Ancestry Inspection (`87746f7`)
- **`git show --no-patch --pretty=raw 87746f7`:** Merge commit with parents `5b25ca6b9f20ecc905b804d8ea85d14ee0c5f051` (`TEST-003` docs) and `2d0f719b75d80723e23e9464e15f1c2fb6c79a66` (PR #18).
- **`git merge-base --is-ancestor 5b25ca6 e5b134c`:** Exit `0` (`5b25ca6` is an ancestor of `e5b134c`).
- **`git diff --stat 5b25ca6..87746f7`:** Empty (zero file changes introduced by the merge; `TEST-003` security corrections remain intact).

## 2. Performance Baseline Observations (`time.perf_counter()`, Windows, Python 3.14.7)
*(Measured in `test_performance_baseline_measurements` against isolated SQLite + `127.0.0.1:8765` W-01 fixture. Candidate budgets in `PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md` remain unapproved planning candidates.)*
- **`create_app` startup (cold, `n=1`):** `0.58 ms`
- **`POST /api/v1/workflows/import` (`n=3`, median):** `29.79 ms`
- **`GET /api/v1/workflows` (`n=5`, median):** `18.42 ms`
- **`POST /api/v1/workflows/{id}/runs` dispatch (`n=1`):** `66.69 ms`
- **Real Playwright V1 execution (`n=1`):** `9722.62 ms`
- **`POST /api/v1/runs/{run_id}/verify` (`n=1`):** `62.11 ms`

## 3. Bounded Execution, `EXE-R01`, `EXE-R02`, Persistence & Approval Recovery
- **`EXE-R01` (Process & Descendant Termination):** `test_exe_r01_descendant_process_termination_and_unconfirmed_lock` verified that on `ExecutionWorker` timeout (`1.0s`), `_WindowsJobObject` (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE` + `TerminateJobObject`) terminated both the `worker_runner` parent subprocess and its spawned child Python process (`not is_process_alive(child_pid)`), set `job.status == "OUTCOME_UNKNOWN"` (`EXECUTION_TIMEOUT`), and set `reservation.status == "ORPHANED"`. Under simulated unconfirmed termination (`_terminate_process_tree -> False`), `job.error_code == "TERMINATION_UNCONFIRMED"` and `reservation.status == "ORPHANED_LOCKED"` blocked new execution (`ExecutionBusyError`).
- **`EXE-R02` (Interrupted Recovery & PID Reuse Assessment):** `test_exe_r02_restart_recovery_sqlite_integrity_and_approval_recovery` verified that restarting `create_app` against an isolated SQLite DB with an interrupted `RUNNING` job (`worker_pid=999999`) transitions the job to `OUTCOME_UNKNOWN` (`INTERRUPTED_AT_STARTUP`), sets the reservation to `ORPHANED` (or `ORPHANED_LOCKED` if `is_pid_alive`), performs zero automatic retries, and passes `PRAGMA integrity_check == "ok"` and `PRAGMA foreign_key_check == []`. **Residual limitation (`EXE-R02`):** `ExecutionReservationModel` stores `worker_pid` without process start time, so PID reuse across an OS restart cannot be distinguished from an active worker (mitigated conservatively by `ORPHANED_LOCKED` rather than killing unverified PIDs).
- **Approval Expiry & Restart-Invalidated `ApprovalVault`:** Verified that expired approvals (`expires_at` in past) and restart-invalidated approvals (new `create_app` without in-memory nonce) are rejected (`403`/`409`) without launching Playwright or creating jobs.

## 4. `EXEC-UI-R03` Polling Cancellation & Startup Scripts
- **`EXEC-UI-R03` (`frontend/src/test/job-polling.test.tsx`):** Added assertions proving logout during an in-flight poll aborts `AbortController`, sets `isPolling = false`, and ignores late responses; switching `jobId` aborts the prior poll and ignores late responses; and `401` stops polling immediately.
- **Startup/Shutdown Scripts (`scripts/start-local.ps1`, `scripts/stop-local.ps1`):** Inspected loopback bindings (`127.0.0.1:8765/8000/5173`), port-in-use checks, and PID tracking in `runtime/local-pids.json`. Because `runtime/manorax.db` already exists (`DB_EXISTS=True`, `PID_EXISTS=False`) and `start-local.ps1` hardcodes `runtime/`, live execution was skipped to protect the existing runtime database; `stop-local.ps1` stops only PIDs listed in `runtime/local-pids.json` (PID-only lookup without start-time verification).

## 5. Validation Results (Observed)
- **`.\.venv\Scripts\python.exe -m pip check`:** `No broken requirements found.` (exit `0`)
- **`tests/test_reliability_acceptance.py` (`task-1900`):** `3 passed in 35.82s` (exit `0`)
- **Existing Worker/Orchestrator/Migration/Concurrency Suites (`task-1888`):** `11 passed` (`test_execution_worker.py` 3, `test_application_orchestrator.py` 3, `test_database_migration.py` 4, `test_authorization_security.py` 1)
- **Frontend (`frontend/`, `task-1905`):** `npm run typecheck` (exit `0`), `npm run lint` (exit `0`), `npm run test:run` (`11` files, `30 passed in 48.21s`, exit `0`).

## 6. Acceptance Reassessment & Preserved Limitations
- **`NFR-02`:** **`PARTIAL`** — timeout containment, `ORPHANED_LOCKED`, restart recovery, concurrency, and baseline timings verified; PID-reuse start-time identity (`EXE-R02`) and unapproved candidate thresholds remain open.
- **`NFR-04`:** **`PARTIAL`** — `pip check`, `typecheck`, `lint`, and Windows test suites passed; `start-local.ps1` lacks isolated DB override for live testing when `runtime/manorax.db` exists.
- **Resolved:** `EXEC-UI-R03` (polling cancellation, job-switch isolation, and `401` stop validated).
- **Preserved Findings & Blockers:** `EXE-R01` (cross-restart/unconfirmed limitation), `EXE-R02` (PID-reuse limitation), `REP-UI-R01` (non-mocked UI recovery), `NTV-064`, `ART-R01`, `ART-R04`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EVD-R01`, `EVD-R02`, `EVD-R03`, and formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`).
