# REV-001 — Repository, Dependency and Architecture Review

- **Task:** `REV-001` (Phase 006 — Review)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `cc0fdb2` (`cc0fdb2fa9de39bf25cc6b8ab568bd73aab29111`)
- **Tested Source Revision:** `87efc61` (`87efc61..cc0fdb2` verified evidence/handover-only: 6 files in `docs/phase-005-test/` and `evidence/005-test/`)
- **Database Schema:** `0.2.0`
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Repository & Hygiene Inventory
- **Implemented Modules:** `manorax/` (core deterministic engine + `manorax/api/` FastAPI control plane), `frontend/` (React 19 + TS + Vite + Tailwind + shadcn/ui-pattern components), `extension/` (Chrome MV3 4-event recorder), `fixture/` (local W-01 V1/V2 reporting demo), `scripts/` (`start-local.ps1`, `stop-local.ps1`), `tests/` (41 test modules + `tests/extension/`).
- **Hygiene Check (`git ls-files` & `.gitignore`):** Zero tracked `.db`, `node_modules/`, `__pycache__/`, `.env`, or `frontend/dist/` artifacts. `.gitignore` covers `.env*` (preserving `.env.example`), `.venv/`, `node_modules/`, `dist/`, `runtime/`, `*.db*`, `browser-profiles/`, `storage_state*.json`, and `*.log`.

## 2. Architecture Assessment & Phase 003 Alignment
- **Backend (`manorax/` & `manorax/api/`):** **ALIGNED** (with approved security enhancements). Modular monolith preserving deterministic core (`schemas.py`, `generator.py`, `executor.py`, `failure_detection.py`, `repair.py`, `approval.py`, `authorization.py`, `verifier.py`, `store.py`, `revision_service.py`) behind `LocalSecurityMiddleware` (Host, Origin, CORS, body limit, no-store), `BootstrapManager` + `SessionManager` (`HttpOnly` cookie + `X-CSRF-Token`), `ApplicationOrchestrator`, `ExecutionWorker` (1-slot bounded subprocess + `_WindowsJobObject`), and 10 FastAPI routers.
  - *Approved improvements over Phase 003 draft:* `HttpOnly` cookie + CSRF (`BUILD-002`), separate `GET /api/v1/jobs/{job_id}` polling (`BUILD-004`), `/repair-proposals/{id}/runs` (`BUILD-005`), mandatory `expected_active_revision_id` on `/rollback` (`REV-R01`), and `3600s` default session TTL.
- **Database (`manorax/db_models.py`, `manorax/database.py`):** **ALIGNED** at schema `0.2.0` (12 tables: `schema_meta`, `workflows`, `workflow_revisions`, `execution_runs`, `step_results`, `artifacts`, `repair_proposals`, `approvals`, `verification_results`, `audit_events`, `application_jobs`, `execution_reservations`; SQLite WAL + foreign keys).
- **Frontend (`frontend/src/`):** **PARTIALLY ALIGNED**. Active router (`app/router.tsx`) connects all 11 routes (`LoginPage`, `DashboardPage`, `WorkflowsPage`, `WorkflowDetailPage`, `RunsPage`, `RunDetailPage`, `RepairCenterPage`, `RepairProposalPage`, `VerificationPage`, `AuditPage`, `SettingsPage`, `NotFoundPage`) to real `/api/v1/*` endpoints. `DashboardPage` aggregates `/workflows`, `/runs`, and `/repair-proposals` instead of a dedicated `/api/v1/dashboard` endpoint, and `PlaceholderPages.tsx` still retains unused legacy `PlaceholderView` exports from `BUILD-008` (`REV-UI-01`).
- **Chrome MV3 Extension (`extension/manifest.json`):** **ALIGNED**. `manifest_version: 3`, `permissions: ["storage", "tabs"]`, `host_permissions: ["http://127.0.0.1:8765/*"]`, `content_scripts` restricted to `http://127.0.0.1:8765/reports*` (`all_frames: false`).
- **Deployment & Local Ops (`scripts/start-local.ps1`, `stop-local.ps1`, `frontend/vite.config.ts`):** **ALIGNED** for local Windows demo (`OPS-R01` isolated runtime + `start_time_utc`/`executable` ownership checks); Vite dev proxy requires production serving topology for Phase 007 (`UI-R02`).

## 3. Confirmed New Findings (`REV-001`)
1. **`REV-DEP-01` (P1 — Release-Blocking Reproducibility):**
   - **Location:** `requirements.txt` (lines 1–3) and `requirements-dev.txt` (lines 1–3).
   - **Finding:** `requirements.txt` declares only `fastapi==0.168.4`, `uvicorn==0.58.0`, and `pydantic==2.14.4`. `sqlalchemy` (installed `2.1.10`, imported by `manorax/database.py`, `db_models.py`, `store.py`, `revision_service.py`) is absent from both manifests, and `playwright==1.66.1` (imported by `manorax/executor.py`, `repair.py`) is declared only in `requirements-dev.txt`.
   - **Recommended Action (`REV-005`):** Pin `sqlalchemy==2.1.10` and `playwright==1.66.1` in `requirements.txt` (matching installed `.venv` versions).
2. **`REV-UI-01` (P2 — Non-Blocking Maintainability):**
   - **Location:** `frontend/src/pages/PlaceholderPages.tsx` (lines 9–162).
   - **Finding:** Unused `PlaceholderView` and legacy placeholder page exports (`DashboardPage`, `WorkflowsPage`, `WorkflowDetailPage`, `RunsPage`, `VerificationPage`, `AuditPage`) remain in `PlaceholderPages.tsx` alongside active `SettingsPage` and `NotFoundPage`.
   - **Recommended Action (`REV-002` / `REV-005`):** Remove dead placeholder exports if appropriate.

## 4. Validation Results (Observed)
- **`.\.venv\Scripts\python.exe --version`:** `Python 3.14.7`
- **`.\.venv\Scripts\python.exe -m pip check`:** `No broken requirements found.` (exit `0`)
- **`.\.venv\Scripts\python.exe -m pytest tests --collect-only -q`:** `234 tests collected in 4.85s` (exit `0`)
- **`node --version` / `npm --version`:** `v24.21.0` / `11.19.0`
- **`frontend/` `npm ls --depth=0`:** Clean (exit `0`); `npm run typecheck`: exited `0`; `npm run lint`: exited `0`
- **`git diff --check` / `git status --short`:** Clean prior to creating this review artifact.
- **Note:** Network vulnerability scanning (`pip-audit` / `npm audit`) was not performed in this offline/sandboxed review.

## 5. Preserved Limitations & Governance Blockers
- **Technical Limitations:** `EXE-R01`, `EXE-R02`, `REP-UI-R01`, `ART-R01`, `ART-R04`, `NTV-064`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EVD-R01`, and `REG-R02` root-cause distinction.
- **Formal Governance Blockers:** `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`.
- **Next:** Ready for **`REV-002` (Code Quality, Maintainability and Implementation Review)**.
