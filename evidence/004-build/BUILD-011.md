# BUILD-011 Implementation Evidence — Verification, Promotion, Rollback, Audit & Artifact UI

- **Task:** `BUILD-011` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `d3bbbdf`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Resolutions & Implemented Features
- **`EXEC-UI-R01` (Active Revision Binding):** Added `StaleRevisionError` (`409 STALE_REVISION`) in `manorax/api/services/orchestrator.py` and `manorax/api/routers/runs.py` when an explicit `revision_id` no longer matches `wf_row.active_revision_id` before any reservation or browser launch.
- **`REG-R01` (Live-Server Isolation):** Updated `tests/test_frontend_browser_integration.py`, `tests/test_frontend_workflow_integration.py`, `tests/test_frontend_execution_integration.py`, and `tests/test_frontend_verified_lifecycle.py` to launch `node vite.js` directly (avoiding `npm.cmd` child-tree orphans on Windows) and synchronize port release (`_wait_port_free`), eliminating both live-port skips in the full regression run.
- **Verification UI (`frontend/src/features/verification/`):** `VerificationPanel` on `RunDetailPage`, `VerificationChecks`, and run-centric `VerificationPage` (`POST /api/v1/runs/{run_id}/verify`, `GET /api/v1/runs/{run_id}/verification`), preserving `ACTIONS_COMPLETED != VERIFIED`, missing-vs-`NOT_VERIFIED` distinction, and unavailable global verification totals.
- **Revision Promotion & Rollback (`frontend/src/features/revisions/`, `WorkflowDetailPage.tsx`, `RevisionHistory.tsx`):** `PromotionDialog` (`POST /api/v1/workflows/{id}/promote` with `expected_active_revision_id` compare-and-swap and `confirm_promotion: true`) and `RollbackDialog` (`POST /api/v1/workflows/{id}/rollback` with `reason` and `confirm_rollback: true`), preserving Option B execution reuse and historical revision records without auto-execution.
- **Secure Artifact Download & Audit History (`frontend/src/features/artifacts/`, `frontend/src/features/audit/`):** `ManoraxApiClient.requestBinary`, `ArtifactPanel` (`GET /api/v1/runs/{id}/artifacts`, authenticated Blob download with `URL.revokeObjectURL` cleanup and no error-as-CSV downloads), and `AuditPage` (`GET /api/v1/audit` with `workflow_id`, `run_id`, `event_type` filters, pagination, and safe plain-text JSON detail inspection).

## Validation Results
- `npm run typecheck` (`frontend/`): exited `0`
- `npm run lint` (`frontend/`): exited `0`
- `npm run test:run` (`frontend/`): exited `0` (`11` files, `26 passed`)
- `npm run build` (`frontend/`): exited `0` (`dist/index.html 0.50 kB`, `dist/assets/index-CggG48Le.css 27.35 kB`, `dist/assets/index-Co_VlDFb.js 434.08 kB`)
- Sequential real-browser suite (`test_frontend_browser_integration.py`, `test_frontend_workflow_integration.py`, `test_frontend_execution_integration.py`, `test_frontend_verified_lifecycle.py`): `5 passed in 171.71s (0:02:51)` (`0` skips)
- `.\.venv\Scripts\python.exe -m pip check`: `No broken requirements found.`
- `node --test tests/extension/recorder.test.mjs`: `6/6` passed (`95.6328ms`)
- `.\.venv\Scripts\python.exe -m pytest tests -v`: `221 passed, 2 skipped in 515.35s (0:08:35)` (`223` collected; only the `2` preserved `NTV-064` Windows symlink skips)

## Preserved Gates & Limitations
- Open governance/technical gates preserved: `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, `NTV-064`, `ART-R01`, `EXE-R01/R02`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EXEC-UI-R02`/`R03`, `REP-UI-R01`.
- `BUILD-012` and Phase 004 closure remain open.
