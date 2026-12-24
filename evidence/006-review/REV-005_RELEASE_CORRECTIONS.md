# REV-005 — Release-Critical Defect Corrections & Clean-Install Validation

- **Task:** `REV-005` (Phase 006 — Review)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `6a45550` (`6a455504409177eaf1c90c01bfc0c354153fa1e7`)
- **Final Frozen Source Revision:** `34458f6` (`34458f681beab98af0398c3fad9bd280286e5850`)
- **Database Schema:** `0.2.0` (preserved)
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. `REV-DEP-01` Resolution & Clean-Install Reproducibility (`8758cef`)
- **Verified `.venv` Metadata (`pip show`):** `SQLAlchemy==2.1.10`, `playwright==1.66.1`, `fastapi==0.168.4`, `uvicorn==0.58.0`, `pydantic==2.14.4`, `pytest==9.2.0`.
- **Manifest Corrections:** Added `sqlalchemy==2.1.10` and `playwright==1.66.1` to `requirements.txt` (`8758cef`); removed redundant `playwright==1.66.1` from `requirements-dev.txt` (which retains `-r requirements.txt` and `pytest==9.2.0`).
- **Clean-Install Validation (`task-2486`):** Created isolated temporary venv (`manorax_clean_venv_test` in `%TEMP%`, without `--system-site-packages`), installed `requirements.txt`, passed `pip check` (`No broken requirements found.`), imported `fastapi`, `uvicorn`, `pydantic`, `sqlalchemy`, `playwright`, initialized SQLite `schema=0.2.0`, instantiated `create_app`, and launched Playwright Chromium `161.0.8219.4` headless (`CLEAN_ENV_OK schema=0.2.0 chromium=161.0.8219.4`, exit `0`).
- **Status:** **`REV-DEP-01` RESOLVED**. (Dependency vulnerability scanning `pip-audit`/`npm audit` remains `NOT RUN`; clean frontend `npm ci` in a separate copy remains `NOT RUN`, though `frontend/package-lock.json` is present and `npm ls --depth=0` exited `0`.)

## 2. `EXE-R01` Real Browser Descendant Termination (`2c85c55`)
- Added `test_exe_r01_real_playwright_chromium_descendant_termination` in `tests/test_reliability_acceptance.py` (`2c85c55`).
- Verified that on `ExecutionWorker` timeout (`12.0s`), after `sync_playwright().start()` + `chromium.launch(headless=True)` spawned real `node.exe` (Playwright driver) and `chrome*` (Chromium) descendants (verified via Win32 `CreateToolhelp32Snapshot`), `_WindowsJobObject` (`KILL_ON_JOB_CLOSE` + `TerminateJobObject`) terminated `worker_runner`, `node.exe`, and all Chromium descendants, set `job.status == "OUTCOME_UNKNOWN"` (`EXECUTION_TIMEOUT`), and set `reservation.status == "ORPHANED"`.
- **Targeted Result (`task-2500`):** `4 passed in 44.52s` (exit `0`).

## 3. `EXE-R02` Interrupted Recovery & Multi-Instance Assessment
- Inspected `manorax/store.py:834-880` (`recover_interrupted_jobs_and_reservations`) and `manorax/api/services/worker_runner.py`.
- Single-instance crash recovery is fail-closed: `KILL_ON_JOB_CLOSE` terminates the job object on parent process exit; if `worker_pid` is still alive on startup, recovery sets `ORPHANED_LOCKED` (blocking new execution).
- **Multi-Instance Operational Boundary:** Running multiple backend instances concurrently against the same SQLite database is unsupported (`scripts/start-local.ps1` enforces single-instance PID file and port checks) because a second startup would mark a live job `OUTCOME_UNKNOWN` / `ORPHANED_LOCKED`. `EXE-R02` remains `PARTIALLY VALIDATED` (no PID start-time column in `ExecutionReservationModel`).

## 4. Integration Fixture Teardown Hardening (`34458f6`)
- Initial full-suite runs (`task-2508`: `7 failed, 226 passed, 2 skipped`; `task-2545`: `4 failed, 229 passed, 2 skipped`) revealed `OUTCOME_UNKNOWN` / readiness timeouts in tests lacking `REG-R02` hardened `127.0.0.1:8765` teardown.
- Hardened `_run_fixture_8765` / `_run_fixture_server` (`timeout_graceful_shutdown=1`, `force_exit=True`, `srv.close()`, `_wait_port_free`) in `test_api_runs.py`, `test_application_orchestrator.py`, `test_functional_acceptance.py`, and `test_reliability_acceptance.py` (`34458f6`). Subsequent full Python suite passed (`233 passed, 2 skipped`).

## 5. Preserved Findings & Limitations
- `REP-R01` (in-process repair discovery), `REP-UI-R01` (live UI restart recovery), `ART-R01` (Windows pre-open TOCTOU), `ART-R04` (`os.O_NOFOLLOW` absent on Windows), `NTV-064` (`WinError 1314`, 2 skips), `REV-REL-01` (sequential validation mitigation), `UI-R02` (Phase 007 deploy topology), `EVD-R01`, and formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) remain preserved.
