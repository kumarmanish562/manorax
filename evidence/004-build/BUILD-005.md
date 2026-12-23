# BUILD-005 Implementation Evidence — Repair Proposals, APPROVE/DENY & Authorized Repaired Execution

- **Task:** `BUILD-005` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `bc61737`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## BUILD-004 Safety Review Resolutions
- **`EXE-R01` / `EXE-R05` (Process-Tree Containment & Job Object):** Added `CREATE_NEW_PROCESS_GROUP` on Windows and explicit boolean return check on `AssignProcessToJobObject`; `worker_runner.py` blocks on `sys.stdin.read()` before importing or launching Playwright so Job Object assignment completes before any browser descendant can spawn.
- **`EXE-R02` / `EXE-R03` / `EXE-R04`:** Conservative `ORPHANED_LOCKED` / `ORPHANED` recovery, `0.1.0` -> `0.2.0` preservation, and real subprocess timeout cleanup verified.

## Files Created / Modified
- `manorax/api/schemas/repairs.py`
- `manorax/api/services/repair_service.py` (`RepairService`, in-memory `ApprovalVault`)
- `manorax/api/routers/repairs.py`
- `manorax/store.py` (modified: proposal/approval queries, `proposal_id`/`approval_id` on `acquire_execution_reservation_and_job`)
- `manorax/api/services/execution_worker.py` (modified: `EXE-R01`/`EXE-R05` + optional stdin approval payload)
- `manorax/api/services/worker_runner.py` (modified: passes `DurableApprovalStore` + `ApprovalRecord` to `execute_workflow`)
- `manorax/api/services/orchestrator.py` (modified: `request_repaired_execution`)
- `manorax/api/app.py` (modified: `ApprovalVault` lifespan + `repairs.router`)
- `tests/test_repair_service.py`, `tests/test_api_repairs.py`, `evidence/004-build/BUILD-005.md`

## Contracts & Boundaries
- `POST /api/v1/runs/{run_id}/repair-proposals` (`require_authenticated_csrf`)
- `GET /api/v1/repair-proposals` & `GET /api/v1/repair-proposals/{proposal_id}` (`require_authenticated_session`)
- `POST /api/v1/repair-proposals/{proposal_id}/decision` (`require_authenticated_csrf`, `APPROVE`/`DENY`, never returns raw nonce)
- `POST /api/v1/repair-proposals/{proposal_id}/runs` (`require_authenticated_csrf`, `202 Accepted`, atomic single-use approval consumption in `execute_workflow` via `DurableApprovalStore`)
- Preserves V1-to-V2 repair scope, V2-to-V3 fail-closed rejection, `APPROVAL_REQUIRED`, and `0.2.0` schema; verification/promotion/rollback/artifact download remain in `BUILD-006`, Option B in `BUILD-007`.
