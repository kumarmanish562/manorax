# TEST-001 — Repository Preflight, Existing Test Inventory, Requirements Traceability & Coverage Gap Analysis

- **Task:** `TEST-001` (Phase 005 — Test)
- **Date:** 2026-12-23
- **Branch / HEAD:** `feat/manorax-mvp` at `2f5cdc4` (`2f5cdc4244b2ba49f5fdbc8d7aefa9d729495c37`)
- **Codex Model / Effort:** Not exposed by the current Codex integration (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Baseline Test Inventory (Observed)
- **Python Test Collection (`.\.venv\Scripts\python.exe -m pytest tests --collect-only -q`):** `225 tests collected in 1.97s` across 37 test modules (collection inventory only; not an execution pass).
- **Chrome MV3 Recorder (`node --test tests/extension/recorder.test.mjs`):** `6/6` test groups passed (`125.6051ms`, exit `0`).
- **Frontend Vitest (`npm run test:run` in `frontend/`):** `11` files, `26/26` passed (`21.42s`, exit `0`). *(Mocked `fetch` unit/integration tests.)*

## 2. P0 Requirements & Acceptance Traceability Summary
- **P0-01 / FR-001 (Browser Recording):** `tests/extension/recorder.test.mjs`, `tests/test_extension_integration.py`, `tests/test_integration_e2e.py`.
- **P0-02 / FR-002 (Workflow Generation & Import):** `tests/test_schemas.py`, `tests/test_generator.py`, `tests/test_api_workflows.py`, `frontend/src/test/workflow-import.test.tsx`.
- **P0-03 / FR-002, FR-009 (Workflow Management & Inspection):** `tests/test_api_workflows.py`, `tests/test_frontend_workflow_integration.py`, `frontend/src/test/workflows.test.tsx`, `frontend/src/test/dashboard.test.tsx`.
- **P0-04 / FR-003 (Deterministic Execution & Orchestration):** `tests/test_execution_worker.py`, `tests/test_application_orchestrator.py`, `tests/test_api_runs.py`, `tests/test_frontend_execution_integration.py`, `frontend/src/test/executions.test.tsx`.
- **P0-05 / FR-011 (Monitoring & Audit):** `tests/test_api_audit.py`, `frontend/src/test/job-polling.test.tsx`, `frontend/src/test/audit.test.tsx`.
- **P0-06 / FR-004 (Failure Detection):** `tests/test_failure_detection.py`.
- **P0-07, P0-08 / FR-005, FR-006 (Repair Discovery & Proposals):** `tests/test_repair.py`, `tests/test_repair_service.py`, `tests/test_healing_integration.py`, `tests/test_api_repairs.py`.
- **P0-09 / FR-007 (Outcome Verification):** `tests/test_verifier.py`, `tests/test_verifier_security.py`, `tests/test_outcome_integration.py`, `tests/test_api_verification.py`, `frontend/src/test/verification.test.tsx`.
- **P0-10 / FR-008 (Human Approval):** `tests/test_approval.py`, `tests/test_durable_approval.py`, `tests/test_api_repairs.py`, `frontend/src/test/repairs.test.tsx`.
- **P0-11 / FR-009, FR-010 (Revision History, Promotion, Rollback):** `tests/test_revision_service.py`, `tests/test_api_revision_management.py`, `tests/test_api_promoted_execution.py`, `tests/test_frontend_verified_lifecycle.py`, `frontend/src/test/revisions.test.tsx`.
- **P0-12 / FR-012 (Security, Auth, Artifacts, Safety):** `tests/test_api_security.py`, `tests/test_authorization.py`, `tests/test_authorization_security.py`, `tests/test_artifact_security.py`, `tests/test_api_artifacts.py`, `tests/test_safety_matrix.py`, `tests/test_network_isolation.py`, `tests/test_runtime_independence.py`, `frontend/src/test/app.test.tsx`, `frontend/src/test/artifacts.test.tsx`.

## 3. Mandatory Finding & Assertion Inspection Results
- **`REV-R01` (Optional Rollback Binding):** `RollbackRevisionRequest` (`manorax/api/schemas/revisions.py`) defines `expected_active_revision_id: str | None = None`. `RollbackDialog.tsx` sends `currentActiveRevisionId`, and `rollback_active_revision` (`manorax/revision_service.py`) enforces `prev_active_id != expected_active_revision_id` inside `session_scope` when supplied. However, direct API callers omitting `expected_active_revision_id` bypass reviewed-revision binding — target for `TEST-003`.
- **`ART-R03` (Binary Download Size Enforcement):** `ManoraxApiClient.requestBinary` (`frontend/src/lib/api-client.ts`) checks `Content-Length > 10 * 1024 * 1024` before reading when present, and checks `blob.size` after `response.blob()`. If `Content-Length` is omitted, `response.blob()` allocates before the size check (backend `artifact_service.py` enforces `MAX_ARTIFACT_BYTES`) — target for `TEST-003` streaming-reader check.
- **`REC-R02` (Real Extension Export Through `VERIFIED`):** `tests/test_integration_e2e.py` currently validates real extension export -> import -> V1 `COMPLETED`, stopping before `VERIFIED`, V2 repair, promotion, and Option B reuse — target for `TEST-004`.
- **`EXEC-UI-R03` (Polling Cancellation & Duplicate Submit):** `frontend/src/test/job-polling.test.tsx` asserts `OUTCOME_UNKNOWN`, transient error `monitoringUnavailable`, and unmount `AbortController` abort, but lacks an explicit assertion for logout-mid-poll cancellation — target for `TEST-005`.
- **`REP-UI-R01` (Consumed/Expired/Restart-Invalidated Approval UI):** `frontend/src/test/repairs.test.tsx` tests `APPROVE`, `DENY`, and separate execution, but does not yet assert `409`/`403` UI rejection when an approval is consumed, expired, or invalidated after backend restart — target for `TEST-003` / `TEST-005`.
- **Startup Helpers (`scripts/start-local.ps1`, `scripts/stop-local.ps1`):** Inspected port checks (`8765`, `8000`, `5173`) and PID tracking in `runtime/local-pids.json`; live execution test deferred to `TEST-005`.

## 4. Prioritized Backlog for TEST-002 through TEST-006
1. **`TEST-002`:** Functional & non-functional acceptance matrix across all UI routes, error/empty/loading states, and P0 user stories.
2. **`TEST-003`:** Security & negative tests: `REV-R01` rollback binding, `ART-R03` streaming size guard, `REP-UI-R01` consumed/expired/restart-invalidated approval UI rejection, Option B & artifact negative paths.
3. **`TEST-004`:** `REC-R02` end-to-end real Chrome MV3 extension recording -> export -> import -> V1 `VERIFIED` -> V2 failure -> repair -> `APPROVE` -> repaired `VERIFIED` -> promote -> Option B reuse -> fresh `VERIFIED` -> artifact download -> audit -> rollback.
4. **`TEST-005`:** Performance/latency measurements, worker timeout/interrupted recovery, `EXEC-UI-R03` logout polling cancellation, and `start-local.ps1` / `stop-local.ps1` validation.
5. **`TEST-006`:** Responsive UI (`1440x900`, `1280x800`, `390x844`) and keyboard/ARIA accessibility audit.

## 5. Preserved Blockers & Limitations
Formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) and platform/evidence limitations (`NTV-064`, `ART-R01`, `EXE-R01/R02`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EVD-R01`) remain open and preserved.
