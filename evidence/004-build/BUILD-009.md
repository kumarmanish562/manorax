# BUILD-009 Implementation Evidence — Dashboard, Recorder Import & Workflow Management UI

- **Task:** `BUILD-009` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `2119674`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Implemented Features & API Integration
- **Typed API Client & Common Components:**
  - Extended `ManoraxApiClient` in `frontend/src/lib/api-client.ts` with `requestWithStatus<TResponse>` (retaining relative `/api/v1/...`, `credentials: "same-origin"`, `X-CSRF-Token`, `AbortSignal`, zero mutation retries, `401` handling).
  - Added `frontend/src/features/workflows/workflow-types.ts` and `frontend/src/features/workflows/workflow-api.ts` with runtime shape assertions and `Pagination` (`limit` 1..100, `offset` 0..10000) / `FileDropzone` components.
- **Dashboard (`frontend/src/features/dashboard/`):**
  - Replaced placeholder `DashboardPage` with live workspace overview (`GET /api/v1/workflows`, `GET /api/v1/runs`, `GET /api/v1/repair-proposals`, `GET /api/v1/audit`, `GET /api/v1/health`).
  - Displays authoritative totals (`WorkflowListResponse.total`, `RunListResponse.total`, `RepairProposalListResponse.total`) and an honest `Unavailable` state for global verified outcomes (no global verification count endpoint exists).
- **Recorder Import (`WorkflowImportDialog.tsx`, `recorder-validation.ts`):**
  - Drag-and-drop and keyboard-accessible `.json` selection, bounded `220 KB` client-side size limit (below backend `262,144` byte limit), schema v0.1.0 / `status: "stopped"` / max 50 events check, and untrusted client-side preview.
  - Explicit CSRF-protected `POST /api/v1/workflows/import` with `{ session }`, duplicate-submit lock, `201` created vs `200` identical duplicate handling, `400`/`401`/`403`/`409`/`413`/`422` sanitized errors, uncertain network outcome guidance without automatic retry, and no automatic workflow execution, repair approval, or revision promotion.
- **Workflow List, Detail, Steps, Revisions & Outcome Spec (`frontend/src/features/workflows/`):**
  - `WorkflowsPage`: paginated table (`limit=20`), honest current-page filter (`Workflow ID` or `name` on current page only), loading/error/empty states.
  - `WorkflowDetailPage`: workflow summary, `404` handling, ordered read-only `WorkflowStepViewer`, `RevisionHistory` + `RevisionDetail` (`GET /api/v1/workflows/{id}/revisions/{rev_id}` preserving `ACTIVE` != `VERIFIED` semantics), and read-only `OutcomeSpecification` (`CsvVerificationConfig`).

## Validation Results
- `npm run typecheck` (`frontend/`): exited `0`
- `npm run lint` (`frontend/`): exited `0`
- `npm run test:run` (`frontend/`): exited `0` (`4` files, `14 passed`)
- `npm run build` (`frontend/`): exited `0` (`dist/index.html 0.50 kB`, `dist/assets/index-DlesJ_jX.css 26.30 kB`, `dist/assets/index-CkvLIuX7.js 362.86 kB`)
- `.\.venv\Scripts\python.exe -m pytest tests/test_frontend_browser_integration.py tests/test_frontend_workflow_integration.py -v`: `2 passed in 35.72s` (real Playwright Chromium against live FastAPI + Vite)
- `.\.venv\Scripts\python.exe -m pip check`: `No broken requirements found.`
- `node --test tests/extension/recorder.test.mjs`: `6/6` passed (`91.145ms`)
- `.\.venv\Scripts\python.exe -m pytest tests -v`: `218 passed, 2 skipped in 402.79s` (`220` collected; `2` `NTV-064` Windows symlink skips)

## Preserved Gates & Limitations
- Open governance/technical gates preserved: `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, `NTV-064`, `ART-R01`, `EXE-R01/R02`.
- Execution, repair approval (`BUILD-010`), promotion/rollback, and artifact download (`BUILD-011`) remain unimplemented placeholders.
