# BUILD-012 Implementation Evidence — Complete Application Integration & Engineering Closure

- **Task:** `BUILD-012` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `26edece`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Final Review Resolutions
- **`REC-R01` (Resolved):** `tests/test_integration_e2e.py::test_real_extension_record_export_import_and_execute` loads the unpacked `extension/` in headless Playwright Chromium, records the 4 W-01 events via the actual popup `#start-btn`/`#stop-btn`/`#export-btn`, imports that real exported JSON via `POST /api/v1/workflows/import`, and executes it on V1 (`COMPLETED`).
- **`EXEC-UI-R01` (Resolved):** `ManoraxStore.acquire_execution_reservation_and_job` atomically enforces `expected_active_revision_id` inside `BEGIN IMMEDIATE`, preserving `ExecutionBusyError` (`409`) separately from `StaleRevisionError` (`409 STALE_REVISION`). Validated by `test_stale_execution_revision_and_stale_rollback_rejected_atomically`.
- **`REV-R01` (Resolved):** Added optional `expected_active_revision_id` compare-and-swap to `RollbackRevisionRequest`, `RevisionManagementService.rollback`, `rollback_active_revision`, and `RollbackDialog.tsx` (`409` on stale active revision).
- **`EXEC-UI-R02` (Resolved):** Persisted non-secret `?job=<job_id>` URL query parameter in `WorkflowDetailPage.tsx` and `RepairProposalPage.tsx` so page reload resumes `useJobPolling` without storing credentials.
- **`ART-R03` (Inspected & Hardened):** `ManoraxApiClient.requestBinary` checks `response.ok` before `.blob()`, enforces a `10 MB` client download bound, extracts safe `Content-Disposition` filenames, and `ArtifactPanel.tsx` revokes temporary object URLs.
- **Settings & Startup Polish:** Updated `SettingsPage` (`PlaceholderPages.tsx`) with truthful loopback environment, connectivity, schema version, session logout, and scope/limitations; added `scripts/start-local.ps1` and `scripts/stop-local.ps1` tracking only owned PIDs in `runtime/local-pids.json`.

## Validation Results
- `npm run typecheck` (`frontend/`): exited `0`
- `npm run lint` (`frontend/`): exited `0`
- `npm run test:run` (`frontend/`, `maxWorkers: 2`): exited `0` (`11` files, `26 passed`)
- `npm run build` (`frontend/`): exited `0` (`dist/index.html 0.50 kB`, `dist/assets/index-D1lzRb2d.css 27.40 kB`, `dist/assets/index-DxYHY2iu.js 436.94 kB`)
- `.\.venv\Scripts\python.exe -m pip check`: `No broken requirements found.`
- `node --test tests/extension/recorder.test.mjs`: `6/6` passed (`322.1404ms`)
- `.\.venv\Scripts\python.exe -m pytest tests -v -rs`: `223 passed, 2 skipped in 710.17s (0:11:50)` (`225` collected; only the `2` preserved `NTV-064` Windows symlink skips).

## Preserved Gates & Limitations
- Open governance/technical gates preserved: `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, `NTV-064`, `ART-R01`, `EXE-R01/R02`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EXEC-UI-R03`, `REP-UI-R01`, `EVD-R01`.
