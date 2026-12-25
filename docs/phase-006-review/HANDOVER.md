# Phase 006 to Phase 007 Handover (`Deploy`)

- **From:** Phase 006 — Review (`REV-001`–`REV-006`)
- **To:** Phase 007 — Deploy (`DEPLOY-001`–`DEPLOY-005`)
- **Date:** 2026-12-25
- **Branch:** `feat/manorax-mvp`
- **Final Tested Source Revision:** `34458f6` (`34458f681beab98af0398c3fad9bd280286e5850`)
- **Database Schema:** `0.2.0`
- **Supported Environment:** Windows (`Python 3.14.7`, `Node.js v24.21.0`, `npm 11.19.0`, Playwright `1.66.1`, Chromium `161.0.8219.4`, SQLAlchemy `2.1.10`, FastAPI `0.168.4`).

## 1. Verified Baseline & Architecture
- **Architecture:** Local-first modular monolith (`manorax/` deterministic engine + `manorax/api/` FastAPI control plane + `frontend/` React/TS UI + `extension/` Chrome MV3 4-event recorder + `fixture/` W-01 demo).
- **W-01 Scope:** `http://127.0.0.1:8765/reports` (`navigate`, `select_option`, `download`), V1->V2 repair (`#export-csv` -> `#download-report`), explicit `APPROVE`/`DENY`, Option B promoted-revision binding, independent CSV verification, mandatory CAS rollback, redacted audit.
- **Final Regression (`34458f6`):** `269` distinct passing cases (`233` Python + `6` Node + `30` Vitest), `2` `NTV-064` skips, `0` failed; `typecheck`, `lint`, `vite build`, `pip check` all exited `0`.

## 2. Proposed Phase 007 Deployment Topology & Task Sequence
- **Proposed Direction (Requires `DEPLOY-001` Confirmation):** Windows-first runnable local release on `127.0.0.1` serving compiled `frontend/dist` same-origin from the local FastAPI server (preserving `HttpOnly` cookie, `X-CSRF-Token`, `Host`/`Origin` middleware, and zero public API exposure).
- **Proposed Tasks:**
  1. `DEPLOY-001` (High): Deployment preflight, release topology & mandatory gate confirmation (`PHASE_007_DEPLOYMENT_GATES.md`).
  2. `DEPLOY-002` (High): Production frontend serving (same-origin static + SPA fallback) & enforceable single-instance DB ownership lock.
  3. `DEPLOY-003` (Medium): Clean `npm ci` + clean Python venv packaging, safe startup/shutdown, and installation docs.
  4. `DEPLOY-004` (High): Packaged application smoke tests and actual W-01 demonstration.
  5. `DEPLOY-005` (Medium): Release-candidate validation, deployment evidence, and Phase 008 handover.

## 3. Open Decisions, Limitations & Governance Blockers
- **Owner Decisions Pending:** `P0-03`/`D-UC-008` step-edit scope conflict; `ART-R01`/`ART-R04`/`NTV-064` artifact gate acceptance; `EVD-R01` Codex plugin metadata capture.
- **Preserved Governance Blockers:** `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, `DEP-010`.
- **Entry / Exit:** Phase 007 engineering entry is **`CONDITIONAL GO`**; publication remains **`NO-GO`** until `DG-01`–`DG-10` pass.
