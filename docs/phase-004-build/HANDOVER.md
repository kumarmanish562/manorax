# Phase 004 to Phase 005 Handover

- **From:** Phase 004 — Build (`BUILD-001`–`BUILD-012`)
- **To:** Phase 005 — Test
- **Date:** 2026-12-23
- **Authorized Scope:** Controlled local-first W-01 MVP (`http://127.0.0.1:8765/reports`, loopback control plane `127.0.0.1:8000`, Vite dev UI `127.0.0.1:5173`, Chrome MV3 `extension/`).

## Verified Baseline Evidence
- `evidence/004-build/BUILD-001.md` through `evidence/004-build/BUILD-012.md`
- `docs/phase-004-build/PHASE_004_COMPLETION.md`
- Full Python regression: `223 passed, 2 skipped` (`NTV-064` Windows unprivileged symlink skips only)
- Frontend Vitest: `11` files, `26 passed`; TypeScript, ESLint, and Vite production build exited `0`
- Chrome MV3 recorder unit suite: `6/6` passed

## Phase 005 Test Priorities
1. Execute full-system acceptance, negative/security matrix, and boundary testing against the integrated UI + API + extension stack.
2. Independently inspect assertions in `UI-R01`, `WF-R02`, `EXEC-UI-R03`, and `REP-UI-R01`.
3. Validate `scripts/start-local.ps1` / `scripts/stop-local.ps1` clean startup/teardown on Windows.
4. Preserve all open governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) and platform limitations (`NTV-064`, `ART-R01`, `EXE-R01/R02`, `EVD-R01`).
