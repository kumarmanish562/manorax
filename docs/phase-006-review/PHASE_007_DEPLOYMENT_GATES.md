# Phase 007 Mandatory Deployment Gates (`DEPLOY-001`–`DEPLOY-005`)

- **Updated:** 2026-12-25 (`REV-006`)
- **Proposed Direction:** Windows-first runnable local release on `127.0.0.1` (no public internet exposure of automation APIs).

| Gate ID | Gate Requirement | Current Evidence / Status | Required Phase 007 Action |
|---|---|---|---|
| `DG-01` | Supported Windows runtime & Chromium | `Python 3.14.7`, `Node 24.21.0`, Chromium `161.0.8219.4` verified | Document exact Windows prerequisites & browser install check |
| `DG-02` | Clean Python runtime install (`requirements.txt`) | `PASS` (`8758cef`, `task-2486` temp venv + `schema=0.2.0`) | Re-verify in packaged release directory (`DEPLOY-003`) |
| `DG-03` | Clean frontend `npm ci` & production build | `npm run build` `PASS`; separate-copy `npm ci` `NOT RUN` | Validate `npm ci` + `npm run build` in isolated copy (`DEPLOY-003`) |
| `DG-04` | Same-origin production frontend serving & SPA routing | `UI-R02` pending (Vite dev proxy only) | Serve compiled `frontend/dist` from local backend with SPA fallback (`DEPLOY-002`) |
| `DG-05` | Production API routing, `HttpOnly` cookie & CSRF | Verified via Vite proxy (`BUILD-008`–`012`) | Verify under production serving topology (`DEPLOY-002`/`004`) |
| `DG-06` | Exclusive runtime database ownership (single-instance) | `start-local.ps1` PID/port check only; direct `uvicorn` unprotected | Enforce OS/DB single-instance lock before `recover_interrupted_jobs_and_reservations` (`DEPLOY-002`) |
| `DG-07` | Interrupted execution recovery safety (`EXE-R02`) | `PARTIAL` (`ORPHANED_LOCKED` conservative lock) | Preserve conservative lock; verify under packaged shutdown/restart |
| `DG-08` | Artifact security acceptance (`ART-R01`, `ART-R04`, `NTV-064`) | `OPEN` / `BLOCKED` on Windows | Document accepted Windows limitations or obtain owner gate sign-off |
| `DG-09` | Chrome MV3 extension loading & isolated runtime dirs | `extension/` verified; `OPS-R01` `-RuntimeDir` verified | Package extension load guide + isolated runtime paths (`DEPLOY-003`) |
| `DG-10` | Safe startup/shutdown, clean W-01 smoke & secret exclusion | `test_ops_scripts.py` `PASS`; zero tracked `.env`/`.db` | Run packaged W-01 end-to-end smoke & release integrity check (`DEPLOY-004`/`005`) |
