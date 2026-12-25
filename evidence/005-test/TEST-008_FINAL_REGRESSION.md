# TEST-008 — Final Regression Closure (`REG-R02`)

- **Task:** `TEST-008` (Phase 005 — Test)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `26b91b0`
- **Database Schema:** `0.2.0` (preserved; no schema changes)
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## 1. `REG-R02` Root-Cause Investigation & Correction
- **Symptom (`TEST-007` `task-2149`):** `tests/test_persistence_integration.py::test_full_real_browser_persistence_promotion_restart_and_rollback` failed with `OUTCOME_UNKNOWN` immediately following `tests/test_outcome_integration.py`.
- **Ordered Reproduction (`task-2183`):** `pytest tests/test_outcome_integration.py tests/test_persistence_integration.py -v -rs` passed (`5 passed in 60.51s`), confirming the failure was an intermittent port-`8765` teardown/socket-release race under full-suite load.
- **Root Cause:** `_run_fixture_8765()` in both `tests/test_outcome_integration.py` and `tests/test_persistence_integration.py` lacked `timeout_graceful_shutdown=1`, `server.force_exit = True`, `srv.close()`, and `_wait_port_free(8765)` synchronization.
- **Correction:** Updated `_run_fixture_8765()` in both files to use `_wait_port_free(8765)`, `timeout_graceful_shutdown=1`, `server.force_exit = True`, `srv.close()`, and post-join `_wait_port_free(8765)`.

## 2. Final Complete Regression Results (Observed)
- **`.\.venv\Scripts\python.exe -m pip check`:** `No broken requirements found.` (exit `0`)
- **`.\.venv\Scripts\python.exe -m pytest tests --collect-only -q`:** `234 tests collected` (exit `0`)
- **Complete Python Regression (`.\.venv\Scripts\python.exe -m pytest tests -v -rs`, `task-2195`):**
  - **Result:** `232 passed, 2 skipped, 0 failed in 932.46s (0:15:32)` (exit `0`)
  - **Skips (`2`, `NTV-064`):** `tests/test_artifact_security.py:151` and `tests/test_safety_matrix.py:135` (`[WinError 1314] A required privilege is not held by the client` on unprivileged Windows).
- **Source Consistency Check (`git diff --name-only 26b91b0 -- extension/ frontend/ manorax/ scripts/`):** Empty — `extension/`, `frontend/`, `manorax/`, and `scripts/` are unchanged from `TEST-007` (`task-2159`), where:
  - `node --test tests/extension/recorder.test.mjs`: `6/6` passed (`359.4588ms`, exit `0`)
  - `frontend/` `npm run typecheck`: exited `0`
  - `frontend/` `npm run lint`: exited `0`
  - `frontend/` `npm run test:run`: `11` files, `30 passed in 62.78s` (exit `0`)
  - `frontend/` `npm run build`: exited `0` (`dist/assets/index-B2RsP8FC.js 439.71 kB`, `built in 13.63s`).
- **Distinct Passing Test Cases Across Current Baseline:** `232` Python + `6` Node + `30` Vitest = **`268` passing test cases** (`2` `NTV-064` skipped, `0` failed).
