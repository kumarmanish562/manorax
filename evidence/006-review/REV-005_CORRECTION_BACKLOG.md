# REV-005 — Release-Critical Defect Correction & Final Regression Backlog

- **Prepared:** 2026-12-24 (`REV-004`; updated `REV-005` on `34458f6`)
- **Target Phase / Task:** Phase 006 — `REV-005` (`COMPLETED`)

## 1. Mandatory Release-Blocking Corrections (`P0`/`P1`)
1. **`REV-DEP-01` (P1 — `RESOLVED` in `8758cef`):**
   - Verified `SQLAlchemy==2.1.10` and `playwright==1.66.1` in `.venv`; pinned both in `requirements.txt` and removed redundant `playwright` from `requirements-dev.txt`.
   - Validated clean install in isolated temp venv (`CLEAN_ENV_OK schema=0.2.0 chromium=161.0.8219.4`, exit `0`).
2. **Interrupted Recovery / Descendant Safety (`EXE-R01` / `EXE-R02` — `2c85c55`):**
   - Added `test_exe_r01_real_playwright_chromium_descendant_termination` verifying `_WindowsJobObject` terminates `worker_runner`, Playwright `node.exe`, and Chromium descendants on timeout (`4 passed in 44.52s`).
   - Documented single-backend-instance-per-DB operational boundary (`start-local.ps1`).
3. **Complete Sequential Final Application Regression (`34458f6`):**
   - Python: `233 passed, 2 skipped, 0 failed` (`1040.27s`, exit `0`)
   - Node recorder: `6 passed, 0 failed` (`1482.36ms`, exit `0`)
   - Frontend: `typecheck` (0), `lint` (0), `vitest` (`30 passed`, `158.16s`, exit `0`), `vite build` (`19.88s`, exit `0`)

## 2. Preserved Open Findings (Non-Blocking or Environment-Blocked Unless Escalated)
- `REV-REL-01` (P1 mitigated by sequential execution), `REP-R01` (P2), `REP-UI-R01` (Partial), `ART-R01` (Windows TOCTOU), `ART-R04` (`O_NOFOLLOW` absent on Windows), `NTV-064` (`WinError 1314`), `EVD-R01`, `UI-R02` (Phase 007 deploy topology).
- Formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) remain preserved for owner resolution.
