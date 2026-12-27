# DEPLOY-001 — Deployment Preflight & Clean Frontend Reproducibility Evidence

- **Task:** `DEPLOY-001` (Phase 007 — Deploy)
- **Date:** 2026-12-27
- **Branch / HEAD:** `feat/manorax-deployment` at `625b3592a6656cc8dfb1d04fe2727fffd5c571ad`
- **Database Schema:** `0.2.0`
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (High)`.)*

## 1. Repository & Environment Preflight (Observed)
- **Working Tree:** Clean (`git status --short` empty).
- **Python:** `Python 3.14.7` (`.venv`); `pip check` -> `No broken requirements found.` (exit `0`).
- **Node.js / npm:** `v24.21.0` / `11.19.0`.
- **Workspace `frontend/dist/index.html`:** Present (`True`).

## 2. Isolated Frontend Clean-Install Validation (`DG-03`, `task-2734`)
- **Setup:** Copied `frontend/{package.json,package-lock.json,tsconfig.json,vite.config.ts,index.html,src}` to isolated `$env:TEMP\manorax_fe_clean_test` (workspace `frontend/node_modules` untouched; temp directory removed after run).
- **`npm ci`:** `added 287 packages in 20s` (`CI_RC=0`, `20.59s`).
- **`npm run build` (`tsc --noEmit && vite build`):** Succeeded (`dist/index.html 0.50 kB`, `dist/assets/index-D1lzRb2d.css 27.40 kB`, `dist/assets/index-B2RsP8FC.js 439.71 kB`, `BUILD_RC=0`, `11.53s`).
- **Gate Impact:** `DG-03` clean frontend `npm ci` + production build is now **validated** in an isolated directory.

## 3. Gate Readiness Summary (`DG-01`–`DG-10`)
- **`DG-01`–`DG-03`:** Verified (`Python 3.14.7`, `Node 24.21.0`, clean Python venv in `REV-005`, clean frontend `npm ci` + `build` in `DEPLOY-001`).
- **`DG-04`–`DG-06`:** Contracts specified in `docs/phase-007-deploy/DEPLOY-001_TOPOLOGY_AND_GATES.md`; implementation assigned to **`DEPLOY-002`**.
- **`DG-07`–`DG-10`:** Assigned to `DEPLOY-003`–`DEPLOY-005` (with `ART-R01`/`ART-R04`/`NTV-064` Windows limitations preserved).
- **Next:** Ready for **`DEPLOY-002`** upon user review.
