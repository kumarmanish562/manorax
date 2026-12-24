# REV-005 — Release-Critical Defect Correction & Final Regression Backlog

- **Prepared:** 2026-12-24 (`REV-004`)
- **Target Phase / Task:** Phase 006 — `REV-005`

## 1. Mandatory Release-Blocking Corrections (`P0`/`P1`)
1. **`REV-DEP-01` (P1 — Release Blocker):**
   - Verify installed `sqlalchemy` (`2.1.10`) and `playwright` (`1.66.1`) metadata in `.venv`.
   - Declare and pin runtime dependencies accurately in `requirements.txt` (keep test-only tools in `requirements-dev.txt`).
   - Validate clean installation in an isolated temporary virtual environment (`pip install -r requirements.txt`) and confirm runtime imports (`fastapi`, `uvicorn`, `pydantic`, `sqlalchemy`, `playwright`).
2. **Interrupted Recovery / Descendant Safety Assessment (`EXE-R01` / `EXE-R02`):**
   - Verify whether `recover_interrupted_jobs_and_reservations` (`manorax/store.py:834-880`) or `ExecutionWorker` timeout recovery can release a reservation while Playwright/Chromium descendants remain active, and document or tighten any confirmed gap.
3. **Complete Sequential Final Application Regression:**
   - Execute `.\.venv\Scripts\python.exe -m pip check`
   - Execute complete Python regression sequentially (`.\.venv\Scripts\python.exe -m pytest tests -v -rs`)
   - Execute Chrome MV3 recorder tests (`node --test tests/extension/recorder.test.mjs`)
   - Execute frontend `npm run typecheck`, `npm run lint`, `npx vitest run --no-file-parallelism`, and `npm run build`
   - Record final source revision, exact pass/skip/fail counts, and durations.

## 2. Preserved Open Findings (Non-Blocking or Environment-Blocked Unless Escalated)
- `REV-REL-01` (P1 mitigated by sequential execution), `REP-R01` (P2), `REP-UI-R01` (Partial), `ART-R01` (Windows TOCTOU), `ART-R04` (`O_NOFOLLOW` absent on Windows), `NTV-064` (`WinError 1314`), `EVD-R01`, `UI-R02` (Phase 007 deploy topology).
- Formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) remain preserved for owner resolution.
