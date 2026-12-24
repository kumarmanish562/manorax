# BUILD-010 Implementation Evidence — Workflow Execution & Self-Healing UI

- **Task:** `BUILD-010` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `a78eafb`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Implemented Features & API Integration
- **Execution Controls & Bounded Job Polling (`frontend/src/features/executions/`):**
  - `WorkflowDetailPage` + `RunExecutionDialog`: explicit confirmation bound to `workflow.active_revision_id`, duplicate-submit lock, CSRF-protected `POST /api/v1/workflows/{workflow_id}/runs` (`202 Accepted`), and `EXECUTION_BUSY` / `APPROVAL_REQUIRED` / uncertain-dispatch handling without automatic retries.
  - `useJobPolling` + `JobStatusPanel`: sequential `GET /api/v1/jobs/{job_id}` polling (`1000ms` initial interval, `maxPolls=60`, exponential backoff up to `3` consecutive transient errors), immediate `AbortController` cleanup on unmount/logout/terminal states (`COMPLETED`, `FAILED`, `OUTCOME_UNKNOWN`).
  - `RunsPage` & `RunDetailPage` (`RunTimeline`, `FailureDetails`): paginated `GET /api/v1/runs`, `workflow_id` filter, ordered step timeline, sanitized artifact metadata, explicit `ACTIONS_COMPLETED != VERIFIED` boundary, and `Generate repair proposal` (`POST /api/v1/runs/{run_id}/repair-proposals`) gated on `repair_eligible === true`.
- **Self-Healing & Explicit Human Approval (`frontend/src/features/repairs/`):**
  - `RepairCenterPage` & `RepairProposalPage` (`RepairComparison`, `RepairDecisionDialog`, `RepairedExecutionDialog`): paginated `GET /api/v1/repair-proposals`, original-vs-candidate locator comparison, deterministic rubric score breakdown (`not an AI probability`) and hard-gate checks.
  - Explicit `APPROVE` / `DENY` confirmation (`POST /api/v1/repair-proposals/{proposal_id}/decision`) without automatic execution; separate explicit repaired execution confirmation (`POST /api/v1/repair-proposals/{proposal_id}/runs` with `{ approval_id, confirm_execution: true }`).

## Validation Results
- `npm run typecheck` (`frontend/`): exited `0`
- `npm run lint` (`frontend/`): exited `0`
- `npm run test:run` (`frontend/`): exited `0` (`7` files, `21 passed`)
- `npm run build` (`frontend/`): exited `0` (`dist/index.html 0.50 kB`, `dist/assets/index-De_C6CGk.css 26.83 kB`, `dist/assets/index-D6rq1FHu.js 407.44 kB`)
- Real-browser Playwright integration:
  - `test_real_browser_execution_failure_approval_repaired_run_and_replay_rejection`: PASSED (V1 `ACTIONS_COMPLETED` + CSV on disk, V2 `LOCATOR_NOT_FOUND`, proposal generation, `APPROVE`, explicit repaired execution `ACTIONS_COMPLETED` + CSV on disk, active revision remains `v1`, replay rejected with `403`/`409`, logout & 0 persistent storage).
  - `test_real_browser_repair_denial_blocks_repaired_execution`: PASSED standalone (`1 passed in 39.72s`).
- `.\.venv\Scripts\python.exe -m pip check`: `No broken requirements found.`
- `node --test tests/extension/recorder.test.mjs`: `6/6` passed (`366.04ms`)
- `.\.venv\Scripts\python.exe -m pytest tests -v`: `218 passed, 4 skipped in 479.51s` (`222` collected: `2` `NTV-064` Windows symlink skips + `2` live-port skips when ports `8765`/`8000`/`5173` were still closing between sequential live-server tests).

## Preserved Gates & Limitations
- Open governance/technical gates preserved: `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, `NTV-064`, `ART-R01`, `EXE-R01/R02`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`.
- Independent verification, promotion/rollback, audit viewer, and artifact download (`BUILD-011`) remain unimplemented placeholders.
