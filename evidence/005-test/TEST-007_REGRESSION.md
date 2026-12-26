# TEST-007 — Defect Resolution, Evidence Reconciliation and Complete Regression

- **Task:** `TEST-007` (Phase 005 — Test)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `3d26813` (`3d268130436f7c3f4103206247afa4dff9c13bc8`)
- **Database Schema:** `0.2.0` (preserved; no schema changes)
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Actionable Defect Corrections (`TEST-007`)
1. **`OPS-R01` (Hardened Isolated Startup & Ownership-Verified Shutdown):**
   - Updated `manorax/api/app.py` (`create_app`) to read `MANORAX_DB_PATH` and `MANORAX_ARTIFACTS_DIR` only when `config is None` (validated by `AppConfig`).
   - Updated `scripts/start-local.ps1` with `-RuntimeDir`, `-DbPath`, `-ArtifactsDir`, `-PidFile`, `-FixturePort`, `-BackendPort`, `-FrontendPort`, HTTP `/health` readiness checks, partial-startup cleanup, and BOM-free UTF-8 `local-pids.json` recording `pid`, `start_time_utc`, `executable`, and `role` (zero secrets).
   - Updated `scripts/stop-local.ps1` with `-PidFile` and strict `pid` + `start_time_utc` + `executable` verification (refuses to terminate mismatched/reused PIDs or legacy flat-PID records without identity metadata).
   - Updated `frontend/vite.config.ts` (`MANORAX_VITE_PORT`, `MANORAX_API_TARGET`, defaulting to `5173` and `http://127.0.0.1:8000`) and added `tests/test_ops_scripts.py` (`PASSED`).
2. **Dynamic Port & Timeout Hardening in Integration Tests:**
   - Updated `tests/test_frontend_*.py` to use `_free_port()` for FastAPI/Vite and `45.0s` startup timeouts, and `tests/test_api_repairs.py`, `test_api_revision_management.py`, `test_api_runs.py`, `test_api_promoted_execution.py` to use `60.0s` polling and clean `force_exit` socket teardown on `8765`.

## 2. Evidence Reconciliations (`EVD-R02`, `EVD-R03`, `ART-R04`)
- **`EVD-R02`:** `TEST-003` individual passing runs (`42 + 1 + 3 = 46`) exceeded unique passing cases (`45`) because `test_audit_sanitization_and_executor_approval_boundary` passed in both `task-1758` and `task-1776`.
- **`EVD-R03`:** `TEST-003` Vitest count increased `27 -> 29` because 2 `it(...)` test cases were added (1 in `artifacts.test.tsx` exercising 10 `ART-R03` assertions, and 1 in `repairs.test.tsx` for `REP-UI-R01`).
- **`ART-R04`:** Verified on Windows Python 3.14.7 that `hasattr(os, "O_NOFOLLOW")` is `False` (`None`). Windows symlink/reparse protection relies on pre-open `_has_reparse_or_symlink` (`os.lstat` + `FILE_ATTRIBUTE_REPARSE_POINT`) plus `os.fstat` regular-file check, bounded read, and SHA-256; `O_NOFOLLOW` is enforced only on POSIX platforms that define it.

## 3. Complete Regression Results (Observed)
- **`.\.venv\Scripts\python.exe -m pip check`:** `No broken requirements found.` (exit `0`)
- **`.\.venv\Scripts\python.exe -m pytest tests --collect-only -q`:** `234 tests collected in 1.54s`
- **Complete Python Regression (`.\.venv\Scripts\python.exe -m pytest tests -v -rs`, `task-2149`):** `231 passed, 2 skipped, 1 failed in 878.41s (0:14:38)`
  - *Single failure:* `tests/test_persistence_integration.py::test_full_real_browser_persistence_promotion_restart_and_rollback` (`OUTCOME_UNKNOWN` due to preceding `test_outcome_integration.py` port-`8765` cleanup).
  - *Isolated rerun (`.\.venv\Scripts\python.exe -m pytest tests/test_persistence_integration.py -v`, `task-2154`):* `2 passed in 98.23s (0:01:38)` (exit `0`).
  - *Skips (`2`, `NTV-064`):* `tests/test_artifact_security.py:151` and `tests/test_safety_matrix.py:135` (`[WinError 1314] A required privilege is not held by the client` on unprivileged Windows).
- **Chrome MV3 Recorder (`node --test tests/extension/recorder.test.mjs`, `task-2159`):** `6/6` passed (`359.4588ms`, exit `0`).
- **Frontend (`frontend/`, `task-2159`):**
  - `npm run typecheck`: exited `0`
  - `npm run lint`: exited `0`
  - `npm run test:run`: `11` files, `30 passed in 62.78s` (exit `0`)
  - `npm run build`: exited `0` (`dist/index.html 0.50 kB`, `dist/assets/index-D1lzRb2d.css 27.40 kB`, `dist/assets/index-B2RsP8FC.js 439.71 kB`, `built in 13.63s`).
- **Combined Baseline in `task-2149` + `task-2159`:** `267` passing cases (`231` Python + `6` Node + `30` Vitest; `1` Python failure `REG-R02`, `2` `NTV-064` skipped).
- **Distinct Passing Cases Across `TEST-007` Runs (`task-2149` + `task-2154` + `task-2159`):** `268` distinct passing test cases (`231` full-suite Python + `1` newly passing rerun `test_full_real_browser_persistence_promotion_restart_and_rollback` + `6` Node + `30` Vitest; *corrected from earlier `269` which double-counted `test_wrong_output_persistence_cannot_promote`*). See `TEST-008_FINAL_REGRESSION.md` for the clean `232 passed, 2 skipped, 0 failed` final Python regression.

## 4. Requirements Acceptance Summary (Pre-`TEST-008`)
- **`PASS`:** `FR-001`, `FR-002` (open edit gap preserved), `FR-003`, `FR-004`, `FR-005`, `FR-006`, `FR-007`, `FR-009`, `FR-010`, `FR-011`, `NFR-01`, `NFR-06`, `NFR-07`.
- **`PARTIAL`:** `FR-008` (`REP-UI-R01` live UI post-restart), `FR-012` / `NFR-05` (`ART-R01`, `ART-R04`, `NTV-064`), `NFR-02` (`EXE-R01` Chromium descendant PID enumeration, `EXE-R02` PID start-time identity, unapproved candidate thresholds), `NFR-03` (run-detail/proposal-detail narrow checks & full WCAG 2.2 AA audit), `NFR-04` (Windows-only `start-local.ps1` validated; Linux/macOS unsupported).
- **Formal Governance Blockers Preserved:** `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`.
