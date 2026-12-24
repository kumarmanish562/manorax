# REV-002 — Code Quality, Maintainability and Implementation Review

- **Task:** `REV-002` (Phase 006 — Review)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `fb497ec` (`fb497ecc785a29bf56d6cc21311f64365f9d0244`)
- **Prior Tested Revision:** `87efc61` (`87efc61..fb497ec` verified evidence/handover-only)
- **Database Schema:** `0.2.0` (unchanged)
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Authoritative Inputs & Source Inventory
- **Inspected:** `AGENTS.md`, `docs/master/REQUIREMENTS_BASELINE.md`, `docs/design/PHASE_003_APPLICATION_DESIGN.md`, `docs/design/PHASE_004_IMPLEMENTATION_HANDOVER.md`, `evidence/005-test/TEST-008_ACCEPTANCE.md`, `evidence/005-test/DEFECT_REGISTER.md`, `evidence/006-review/REV-001_ARCHITECTURE_REVIEW.md`.
- **Tracked Source Inventory (`git ls-files`):** `manorax/` (core engine + `manorax/api/`), `frontend/src/` (React/TS features, components, hooks, tests), `extension/` (Chrome MV3 recorder), `scripts/` (`start-local.ps1`, `stop-local.ps1`, `verify-environment.ps1`, `smoke_playwright.py`), `tests/` (Python & Node suites).

## 2. Backend, Workflow, Execution, Repair, Verification & Persistence Review
- **Workflow Generation (`schemas.py`, `generator.py`):** Strict `ConfigDict(extra="forbid", strict=True)`, duplicate JSON key rejection (`_reject_duplicate_keys`), closed 4-event W-01 V1 mapping, canonical JSON/SHA-256.
  - **`FR-002` Step-Edit Scope:** Arbitrary step editing is outside approved P0 W-01 scope; no unauthorized editor was added (recorded for `REV-004`).
- **Deterministic Execution (`executor.py`, `orchestrator.py`, `execution_worker.py`):** Closed action allowlist (`navigate`, `select_option`, `download`), Option B promoted-revision enforcement in `orchestrator.py`, 1-slot bounded subprocess + `_WindowsJobObject`, `ACTIONS_COMPLETED` kept distinct from `VERIFIED`, job `COMPLETED` not conflated with independent verification.
- **Failure Detection & Repair (`failure_detection.py`, `repair.py`, `approval.py`):** Fail-closed preflight classification (`LOCATOR_NOT_FOUND`, `LOCATOR_AMBIGUOUS`, `ELEMENT_SEMANTICS_MISMATCH`, `ELEMENT_NOT_VISIBLE`, `ELEMENT_DISABLED`, `PRE_DISPATCH_TIMEOUT`), deterministic scoring (not represented as AI confidence), bounded W-01 V1-to-V2 repair, thread-safe single-use approval consumption.
- **Verification & Revision Management (`verifier.py`, `revision_service.py`):** Independent CSV validation (path traversal, Windows reserved names, symlink/reparse check, 1 MiB cap, strict decimal regex, SHA-256), transactional promotion & mandatory CAS rollback.
  - **`REV-MNT-01` (P2 — Confirmed & Corrected):** `manorax/revision_service.py:51` raised `"Cannot roll back while an execution reservation is active or locked."` inside `promote_verified_candidate`, and lines `62-65` contained a duplicate unreachable `expected_active_revision_id` check. Both were corrected (`+2/-6` lines).
- **Persistence & API (`database.py`, `db_models.py`, `store.py`, `manorax/api/routers/`, `errors.py`):** Transactional `session_scope` with rollback-on-exception, sanitized `ErrorResponse` (`SECURITY_HEADERS`: `no-store`, `nosniff`), consistent CSRF & session guards.

## 3. Frontend, API Contracts, Dashboard, Polling, Dialogs & REV-UI-01
- **API Contract Consistency:** `manorax/api/schemas/{workflows,runs,revisions}.py` match `frontend/src/features/{workflows,executions,revisions}/*-types.ts` 1:1 on field names, nullability, and pagination (`items`, `total`, `limit`, `offset`).
- **Dashboard Aggregation (`DashboardPage.tsx`):** Not defective. Uses `Promise.allSettled` with `AbortController` + `requestSeqRef`, reads backend `total` across all records (not page `items.length`), distinguishes failed endpoints (`value: null` + `unavailableReason`) from zero, and keeps global verified count explicitly unavailable.
- **Job Polling (`useJobPolling.ts`):** Sequential `window.setTimeout` polling, `maxPolls=60`, `maxConsecutiveErrors=3`, `AbortController` cleanup on unmount/logout/job change, stops on `401` and terminal statuses (`COMPLETED`, `FAILED`, `OUTCOME_UNKNOWN`).
- **Sensitive Dialogs (`RollbackDialog.tsx`):** Explicit `confirm_rollback: true`, `expected_active_revision_id` binding, `submitLockRef` duplicate-submit guard, uncertain-outcome warning (`0/502/504`), `Escape` dismissal, focus restoration.
- **`REV-UI-01` (P2 — Confirmed & Resolved):** `git grep` confirmed `PlaceholderView` and 8 legacy placeholder page exports in `frontend/src/pages/PlaceholderPages.tsx` (lines `9-166`) were unused outside that file (`router.tsx` imports only `SettingsPage` and `NotFoundPage`). Removed the dead exports (`+1/-161` lines), preserving `SettingsPage` and `NotFoundPage`.

## 4. Recorder, Operational Scripts, Tests & Static Inspection
- **Chrome MV3 Recorder (`extension/background.js`, `content.js`):** Serialized `operationQueue`, top-frame `/reports` restriction, strict 4-event capture without credentials/passwords.
- **Operational Scripts (`scripts/start-local.ps1`, `stop-local.ps1`):** `OPS-R01` preserved (`start_time_utc`, `executable`, `-RuntimeDir` isolation, port-in-use preflight).
- **Test Quality (`tests/conftest.py`, `tests/test_ops_scripts.py`, `frontend/src/test/`):** Isolated loopback ports, `tmp_path` DBs, meaningful negative/security assertions. Note: running `pytest` and `vitest` concurrently on Windows caused transient timeout failures (`OUTCOME_UNKNOWN` in `test_api_revision_management.py`; `findByRole` timeout in `repairs.test.tsx`); sequential execution passed cleanly.
- **Static Inspection (`git grep`):** Zero `TODO`, `FIXME`, `: any`, `as any`, or `console.(log|warn|error)` in `frontend/src/` and `extension/`. All `except Exception` blocks in `manorax/` (`execution_worker.py`, `database.py`, `executor.py`, `failure_detection.py`) map to explicit failure codes/states or re-raise after rollback.

## 5. Findings Summary
- **`REV-DEP-01` (P1 — Preserved for `REV-005`):** `requirements.txt` omits `sqlalchemy` (`2.1.10`) and places `playwright==1.66.1` only in `requirements-dev.txt`.
- **`REV-UI-01` (P2 — Resolved in `REV-002`):** Unused `PlaceholderView` and 8 legacy placeholder exports removed from `frontend/src/pages/PlaceholderPages.tsx`.
- **`REV-MNT-01` (P2 — Resolved in `REV-002`):** Copy-pasted rollback error message and unreachable duplicate `expected_active_revision_id` check fixed in `manorax/revision_service.py`.

## 6. Validation Results (Observed, Sequential)
- `.\.venv\Scripts\python.exe -m pip check`: `No broken requirements found.` (exit `0`)
- `.\.venv\Scripts\python.exe -m pytest tests --collect-only -q`: `234 tests collected in 11.05s` (exit `0`)
- `.\.venv\Scripts\python.exe -m pytest tests/test_revision_service.py tests/test_api_revision_management.py -v`: `2 passed in 88.86s (0:01:28)` (exit `0`)
- `frontend/ npm run typecheck`: exit `0`
- `frontend/ npm run lint`: exit `0`
- `frontend/ npx vitest run --no-file-parallelism`: `Test Files 11 passed (11)`, `Tests 30 passed (30)` in `118.87s` (exit `0`)
- `frontend/ npm run build`: `vite build` succeeded (`dist/index.html`, `dist/assets/index-D1lzRb2d.css`, `dist/assets/index-B2RsP8FC.js`, exit `0`)
- **Source Consistency:** Targeted cleanup modified `manorax/revision_service.py` and `frontend/src/pages/PlaceholderPages.tsx`; targeted Python tests and full frontend suite (`typecheck`, `lint`, `vitest`, `build`) passed after final edits. Full Python regression (`232 passed, 2 skipped`) is deferred to `REV-005`.

## 7. Preserved Limitations & Governance Blockers
- **Technical Limitations:** `REV-DEP-01`, `EXE-R01`, `EXE-R02`, `REP-UI-R01`, `ART-R01`, `ART-R04`, `NTV-064`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EVD-R01`, and `REG-R02` root-cause distinction.
- **Formal Governance Blockers:** `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`.
- **Next:** Ready for **`REV-003` (Security, Authorization, Privacy and Reliability Review)**.
