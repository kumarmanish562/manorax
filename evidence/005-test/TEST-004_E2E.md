# TEST-004 — Actual Chrome MV3 Recorder-to-Verified-Outcome Complete End-to-End Lifecycle

- **Task:** `TEST-004` (Phase 005 — Test)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `87746f7` (includes `5b25ca6` `TEST-003` commits)
- **Database Schema:** `0.2.0` (preserved; no schema changes)
- **Codex Model / Effort:** Not exposed by the current Codex integration (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Continuous `REC-R02` Lifecycle Provenance (`tests/test_integration_e2e.py`)
Executed in `test_real_extension_recording_complete_verified_self_healing_lifecycle` using isolated `tmp_path` SQLite DB, isolated artifact root, dedicated Playwright Chromium profile, controlled fixture (`127.0.0.1:8765/reports`), and real FastAPI subprocess:
1. **Real Chrome MV3 Recording & Export:** Loaded unpacked `extension/` (`manifest_version: 3`, `version: 0.1.0`) in Playwright Chromium, clicked `#start-btn` on V1, selected `2026-11` and `sales`, clicked `#export-csv`, observed `event-count === "4"`, clicked `#stop-btn`, exported JSON via `#export-btn`, and verified `schema_version == "0.1.0"`, `status == "stopped"`, `event_count == 4`, and 64-char SHA-256 of exported bytes.
2. **Import & Original V1 Verification:** Bootstrapped local owner session (`POST /api/v1/auth/bootstrap`), imported **that exact exported JSON** (`POST /api/v1/workflows/import`, `201`, `input_classification: "recorder_export"`), executed original revision (`202` -> `COMPLETED`), and independently verified (`POST /api/v1/runs/{orig_run_id}/verify`, `201`, `status == "VERIFIED"`).
3. **Controlled V2 Failure, Repair & `APPROVE`:** Switched fixture to `v2`, executed original revision (`FAILED`, `LOCATOR_NOT_FOUND`, `repair_eligible: true`), generated repair proposal (`#export-csv` -> `#download-report`, `201`), and submitted `APPROVE` (`200`) confirming active revision remained original before execution.
4. **Repaired Execution, Verification & Promotion:** Authorized separate repaired execution (`202` -> `COMPLETED`), verified approval replay rejected (`403`/`409`), independently verified repaired output (`201`, `VERIFIED`, `promotion_eligible: true`), verified wrong-verification promotion rejected (`409`), and promoted candidate (`200`, `PROMOTED`).
5. **Option B Reuse, Fresh Verification & Artifact Integrity:** Executed promoted revision via Option B (`202` -> `COMPLETED`), confirmed `GET /runs/{opt_run_id}/verification` returned `404` before verification, verified fresh `VERIFIED` (`201`, distinct `verification_id`), downloaded `GET /runs/{opt_run_id}/artifacts/report` (`200`, `text/csv`, `<= 1_048_576` bytes), matched recorded SHA-256, and verified CSV contains `2026-11` and `sales`.
6. **Audit, Mandatory-Binding Rollback & Restored V1 Verification:** Verified audit events (`WORKFLOW_CREATED`, `VERIFICATION_COMPLETED`, `REVISION_PROMOTED`, `PROMOTED_AUTHORIZATION_ISSUED`, `PROMOTED_AUTHORIZATION_CONSUMED`), verified omitted `expected_active_revision_id` rollback rejected (`422`), rolled back to original revision (`200`), verified stale candidate execution rejected (`403`), restored fixture to `v1`, executed restored original revision (`COMPLETED`), verified fresh `VERIFIED` (`201`), and verified logout invalidates session (`401`).

## 2. Interaction Boundary Distinction
- **Browser Extension Recording:** Real Chrome MV3 UI (`extension/popup/popup.html`, `content.js`, `background.js`) in Playwright Chromium.
- **Control-Plane Lifecycle (`test_integration_e2e.py`):** Real FastAPI + SQLite + Playwright executor via HTTP APIs after extension export.
- **Graphical UI Lifecycle:** Covered separately by real-browser Playwright + Vite + FastAPI in `tests/test_frontend_verified_lifecycle.py` (`1 passed in 83.35s`).

## 3. Validation Results (Observed)
- **`.\.venv\Scripts\python.exe -m pip check`:** `No broken requirements found.` (exit `0`)
- **`node --test tests/extension/recorder.test.mjs`:** `6/6` passed (`269.9571ms`, exit `0`)
- **`.\.venv\Scripts\python.exe -m pytest tests/test_integration_e2e.py -v -rs` (`task-1840`):** `3 passed in 124.72s (0:02:04)` (exit `0`)
- **`.\.venv\Scripts\python.exe -m pytest tests/test_extension_integration.py -v -rs` (`task-1845`):** `1 passed in 21.27s` (exit `0`)
- **`.\.venv\Scripts\python.exe -m pytest tests/test_functional_acceptance.py -v -rs` (`task-1845`):** `1 passed in 52.35s` (exit `0`)
- **`.\.venv\Scripts\python.exe -m pytest tests/test_frontend_verified_lifecycle.py -v -rs` (`task-1845`):** `1 passed in 83.35s (0:01:23)` (exit `0`)

## 4. Acceptance Reassessment & Preserved Limitations
- **`REC-R02`:** **Resolved** — continuous real Chrome MV3 extension recording through `VERIFIED` -> V2 failure -> repair -> `APPROVE` -> repaired `VERIFIED` -> promotion -> Option B reuse -> fresh `VERIFIED` -> SHA-256 artifact -> audit -> rollback -> restored V1 `VERIFIED` passed.
- **`FR-001` (`P0-01`):** **`PASS`** for W-01 authorized recording, 4-event capture, stop/export, and end-to-end provenance.
- **Preserved Findings & Blockers:** `NTV-064`, `ART-R01`, `ART-R04`, `EXE-R01/R02` (`TEST-005`), `EXEC-UI-R03` (`TEST-005`), remaining `REP-UI-R01`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EVD-R01`, `EVD-R02`, `EVD-R03`, and formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) remain open.
