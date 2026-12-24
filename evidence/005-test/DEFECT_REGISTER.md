# MANORAX Phase 005 — Consolidated Defect & Limitation Register

- **Updated:** 2026-12-24 (`TEST-007`)
- **Branch:** `feat/manorax-mvp`
- **Database Schema:** `0.2.0`

| Finding ID | Description | Req ID | Severity | Status | Evidence / Test | Commit | Residual Risk / Release Impact |
|---|---|---|---|---|---|---|---|
| `REV-R01` | Optional `expected_active_revision_id` allowed rollback CAS bypass | `FR-010`, `FR-012` | Critical | `RESOLVED` | `tests/test_security_test003.py` | `043f88c`, `221067c` | None within P0 scope |
| `ART-R03` | `requestBinary` buffered full body via `.blob()` with 10 MB limit | `FR-012`, `NFR-05` | High | `RESOLVED` | `frontend/src/test/artifacts.test.tsx` (1 MiB streaming) | `ec762f5`, `221067c` | Browser/transport internal buffering |
| `REC-R02` | Extension E2E stopped at `COMPLETED` without `VERIFIED` lifecycle | `FR-001`, `FR-007` | High | `RESOLVED` | `tests/test_integration_e2e.py` (`REC-R02`) | `3bded59` | Bounded to W-01 scope |
| `EXEC-UI-R03` | Missing logout-mid-poll & job-switch cancellation assertions | `FR-011`, `NFR-02` | Medium | `RESOLVED` | `frontend/src/test/job-polling.test.tsx` | `aec4165` | None within mocked UI scope |
| `OPS-R01` | Startup scripts hardcoded `runtime/` & lacked PID ownership check | `NFR-04`, `NFR-05` | High | `RESOLVED` | `tests/test_ops_scripts.py` (`start_time_utc` + `executable` + isolated `-RuntimeDir`) | `e5c568e`, `9a53e54` | Windows-only PowerShell helpers |
| `REG-R02` | `test_full_real_browser_persistence_promotion_restart_and_rollback` returned `OUTCOME_UNKNOWN` in `TEST-007` full run | `NFR-02`, `FR-009` | High | `RESOLVED` | Hardened `8765` fixture teardown (`force_exit` + socket close + `_wait_port_free`) in `test_outcome_integration.py` & `test_persistence_integration.py`; clean full suite `232 passed, 2 skipped, 0 failed` (`task-2195`) | `TEST-008` | None observed |
| `UI-SM-01` | Small-mobile (`320x568`) overflow on `/workflows/:id` & missing `Escape` on mobile drawer | `NFR-03` | Medium | `RESOLVED` | `tests/test_frontend_usability.py` (45/45 checks) | `cc04b4c`, `9017096` | Run-detail & proposal-detail not in 45-check matrix |
| `REP-UI-R01` | Approval rejection UI & expiry/restart recovery | `FR-008`, `NFR-05` | High | `PARTIALLY VALIDATED` | `repairs.test.tsx` (mocked UI), `test_reliability_acceptance.py` (backend) | `221067c`, `16d04df` | Live browser UI recovery after backend restart remains unautomated |
| `EXE-R01` | Worker & spawned child termination on timeout | `NFR-02` | High | `PARTIALLY VALIDATED` | `test_reliability_acceptance.py` (`_WindowsJobObject` + child PID) | `16d04df` | Direct Chromium descendant PID enumeration under timeout not separately asserted |
| `EXE-R02` | Interrupted recovery, PID reuse & exclusive ownership | `NFR-02`, `NFR-06` | High | `PARTIALLY VALIDATED` | `test_reliability_acceptance.py` (`ORPHANED_LOCKED` + `PRAGMA` checks) | `16d04df` | `ExecutionReservationModel` lacks `worker_start_time`; mitigated conservatively |
| `ART-R01` | Windows pre-open path check to `os.open` TOCTOU window | `NFR-05` | High | `OPEN` (`ACCEPTED LIMITATION`) | `manorax/api/services/artifact_service.py` | — | Windows lacks `dir_fd` `openat` |
| `ART-R04` | `os.O_NOFOLLOW` availability on Windows Python 3.14.7 | `NFR-05` | Medium | `OPEN` (`ACCEPTED LIMITATION`) | Verified `hasattr(os, 'O_NOFOLLOW') == False` on Windows | `TEST-007` | Pre-open `_has_reparse_or_symlink` + `fstat` + SHA-256 enforced instead |
| `NTV-064` | Windows unprivileged symlink creation restricted (`WinError 1314`) | `FR-012`, `NFR-05` | High | `BLOCKED` | `test_artifact_security.py`, `test_safety_matrix.py` (2 skipped) | — | Requires Developer Mode / `SeCreateSymbolicLinkPrivilege` |
| `EVD-R01` | OpenAI Codex plugin model & reasoning effort not exposed | Governance | Low | `OPEN` | Preserved honestly across `TEST-001`–`TEST-007` | — | Antigravity setting recorded separately |
| `EVD-R02` | `TEST-003` backend sum `42+1+3=46` vs unique `45` | Governance | Low | `RESOLVED` | `test_audit_sanitization_and_executor_approval_boundary` passed in both `task-1758` and `task-1776` | `TEST-007` | Superseded by `TEST-007` full regression |
| `EVD-R03` | `TEST-003` Vitest count `27 -> 29` vs 10 artifact scenarios | Governance | Low | `RESOLVED` | 2 new `it(...)` cases added (1 containing 10 `ART-R03` assertions, 1 `REP-UI-R01`) | `TEST-007` | Superseded by `30` Vitest cases in `TEST-007` |
| `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04` | Scope notes (50-event client limit, unavailable global verified count, local dev proxy) | `FR-002`, `NFR-03` | Low | `OPEN` | Documented honestly in `SettingsPage` and dashboard | — | Preserve for Phase 007 deploy & Phase 008 |
| `REV-DEP-01` | `sqlalchemy` missing from `requirements.txt` & `playwright` only in `requirements-dev.txt` | `NFR-04` | P1 (Release Blocker) | `OPEN` | `REV-001_ARCHITECTURE_REVIEW.md` | — | Pin verified runtime deps & validate clean install in `REV-005` |
| `REV-UI-01` | Unused `PlaceholderView` & 8 legacy placeholder exports in `PlaceholderPages.tsx` | `NFR-07` | P2 | `RESOLVED` | `git grep`, `typecheck`, `lint`, `vitest` (`30/30`), `vite build` | `REV-002` | None (`SettingsPage` & `NotFoundPage` preserved) |
| `REV-MNT-01` | Copy-pasted rollback message & duplicate unreachable `expected_active_revision_id` check in `promote_verified_candidate` | `FR-009`, `NFR-07` | P2 | `RESOLVED` | `test_revision_service.py`, `test_api_revision_management.py` (`2/2`) | `REV-002` | None |
| `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002` | Formal governance, legal/naming, license & external Handbook V3.0 blockers | Governance | Critical | `BLOCKED` | Preserved per `AGENTS.md` | — | Formal phase/submission closure requires owner resolution |
