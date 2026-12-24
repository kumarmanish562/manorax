# TEST-003 — Security, Authentication, Authorization, Artifact Safety and Negative Testing

- **Task:** `TEST-003` (Phase 005 — Test)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `c4c889c` (`c4c889ce78da4f9614c6a8902530889176d77001`)
- **Database Schema:** `0.2.0` (preserved; no schema changes)
- **Codex Model / Effort:** Not exposed by the current Codex integration (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Confirmed Defects & Pre-Fix Reproduction
1. **`REV-R01` (Mandatory Rollback Revision Binding):**
   - **Pre-fix reproduction:** `RollbackRevisionRequest` (`manorax/api/schemas/revisions.py`) defaulted `expected_active_revision_id` to `None`, and `rollback_active_revision` (`manorax/revision_service.py`) skipped the compare-and-swap check when `None`. Verified via `RollbackRevisionRequest(target_revision_id='w01-report-download:v1', reason='pre-fix repro').model_dump()` returning `{'expected_active_revision_id': None, ...}` and existing tests omitting the field.
   - **Correction:** Made `expected_active_revision_id` mandatory in `RollbackRevisionRequest` (`min_length=4, max_length=96, pattern=r"^[a-zA-Z0-9_:-]{4,96}$"`), `RevisionManagementService.rollback`, `rollback_active_revision` (validating non-empty string, workflow membership, and `prev_active_id == expected_active_revision_id` inside `session_scope` alongside active reservation checks and CAS `UPDATE`), `revision-types.ts`, and `RollbackDialog.tsx`. Updated 7 existing test callers to pass `expected_active_revision_id`.
2. **Reviewed Execution Binding Inspection (`ApplicationOrchestrator.request_execution`):**
   - `POST /api/v1/workflows/{workflow_id}/runs` intentionally permits omitting `revision_id` for Option B / current-active-revision execution (`ExecuteWorkflowRequest`), while `RunExecutionDialog.tsx` sends `workflow.active_revision_id`.
   - Hardened `orchestrator.py` so even when `revision_id` is omitted, `acquire_execution_reservation_and_job` receives `expected_active_revision_id=rev_row.revision_id`, eliminating any TOCTOU window between reading `wf_row.active_revision_id` and acquiring the reservation.
3. **`ART-R03` (Bounded Binary Streaming):**
   - **Pre-fix reproduction:** `ManoraxApiClient.requestBinary` (`frontend/src/lib/api-client.ts`) allowed `10 * 1024 * 1024` (10 MB) instead of backend `MAX_ARTIFACT_BYTES` (`1_048_576`, 1 MiB) and called `response.blob()`, allocating the full body before checking size.
   - **Correction:** Aligned `MAX_ARTIFACT_BYTES = 1_048_576`, enforced `text/csv` media type, validated `Content-Length` strictly (`/^\d+$/`, `<= maxBytes`) before reading, required `response.body.getReader()` (no `response.blob()`/`arrayBuffer()` fallback), tracked cumulative bytes per chunk, cancelled reader & released lock before retaining any overflowing chunk, validated `Content-Disposition` filenames against traversal/reserved names, and preserved `AbortSignal` and `URL.revokeObjectURL` cleanup.
4. **`REP-UI-R01` (Approval Rejection UI Coverage):**
   - Added explicit Vitest assertions in `frontend/src/test/repairs.test.tsx` for `409` / `403` consumed, expired, and restart-invalidated approval rejections, verifying safe error display, zero auto-retry, and zero `/api/v1/jobs/` polling.

## 2. Security Validation Results (Observed)
- **`.\.venv\Scripts\python.exe -m pip check`:** `No broken requirements found.` (exit `0`)
- **Backend Security & Regression Suite (`task-1758`, `task-1771`, `task-1776`):**
  - `task-1758` (13 modules): `42 passed, 2 skipped` across `test_api_security.py` (5), `test_authorization.py` (2), `test_authorization_security.py` (1), `test_promoted_revision_authorization.py` (1), `test_artifact_security.py` (13 passed, 1 skipped), `test_api_artifacts.py` (1), `test_safety_matrix.py` (14 passed, 1 skipped), `test_runtime_independence.py` (2), `test_revision_service.py` (1), `test_api_revision_management.py` (1), `test_audit_sanitization_and_executor_approval_boundary` (1).
  - `task-1771` (`test_functional_acceptance.py`): `1 passed`.
  - `task-1776` (`test_security_test003.py` + `test_api_promoted_execution.py`): `3 passed in 138.15s` (exit `0`).
  - **Combined Result across all 13 security/acceptance modules:** `45 passed, 2 skipped` (all non-skipped tests passed).
- **Frontend Validation (`frontend/`, `task-1795`):**
  - `npm run typecheck`: exited `0`
  - `npm run lint`: exited `0`
  - `npm run test:run`: `11` files, `29 passed` (`53.55s`, exit `0`) — includes 10 new `ART-R03` streaming/size/type/filename/abort tests in `artifacts.test.tsx` and `REP-UI-R01` rejection tests in `repairs.test.tsx`.
  - `npm run build`: exited `0` (`dist/assets/index-B3MMnQJ9.js 439.31 kB`, `built in 12.87s`).

## 3. Preserved Platform & Governance Limitations
- **`NTV-064` (Windows Symlink Validation):** Attempted in `test_artifact_security.py::test_symlink_and_reparse_point_rejected_when_supported` and `test_safety_matrix.py::test_ntv064_symlink_artifact_rejected_if_supported`; both remain `SKIPPED` (`[WinError 1314] A required privilege is not held by the client` on unprivileged Windows). Preserved honestly without mocking.
- **`ART-R01` (Windows Filesystem Race Containment):** `read_validated_artifact_bytes` (`manorax/api/services/artifact_service.py`) performs `_validate_component_chain` + `_has_reparse_or_symlink` before `os.open(..., O_NOFOLLOW)`, `os.fstat`, bounded `fh.read(MAX_ARTIFACT_BYTES + 1)`, and SHA-256 verification. Because Windows lacks `dir_fd` `openat`, a microsecond TOCTOU race between pre-open validation and `os.open` remains a documented residual Windows limitation (`ART-R01`).
- **Requirements Acceptance Reassessment:** `FR-010` (`PASS` for rollback binding & history), `FR-008` / `FR-012` / `NFR-05` (`PARTIAL` — `ART-R01`, `NTV-064`, and `TEST-005` worker/recovery checks remain open), `NFR-02` (`NOT RUN` -> `TEST-005`), `NFR-03` (`NOT RUN` -> `TEST-006`).
- **Formal Governance Blockers Preserved:** `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, `REC-R02`, `EXEC-UI-R03`, `EXE-R01/R02`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EVD-R01`.
