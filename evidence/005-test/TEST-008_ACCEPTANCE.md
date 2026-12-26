# TEST-008 — Final Phase 005 Acceptance Assessment

- **Task:** `TEST-008` (Phase 005 — Test)
- **Date:** 2026-12-24
- **Branch:** `feat/manorax-mvp`
- **Database Schema:** `0.2.0`
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Functional Requirements Acceptance Matrix (`FR-001`–`FR-012`)

| ID | Capability | Status | Evidence & Remaining Gap |
|---|---|---|---|
| `FR-001` | Record browser actions | `PASS` | `recorder.test.mjs` (`6/6`), `test_extension_integration.py`, `test_integration_e2e.py` (`REC-R02` continuous W-01 lifecycle). |
| `FR-002` | Create structured workflows | `PASS` | `test_schemas.py`, `test_generator.py`, `test_api_workflows.py`, `workflow-import.test.tsx`, `workflows.test.tsx` (arbitrary step-edit governance gap preserved). |
| `FR-003` | Execute workflows | `PASS` | `test_execution_worker.py`, `test_application_orchestrator.py`, `test_api_runs.py`, `executions.test.tsx`. |
| `FR-004` | Detect failures | `PASS` | `test_failure_detection.py`, `test_api_runs.py` (`LOCATOR_NOT_FOUND` on V2). |
| `FR-005` | Discover alternatives | `PASS` | `test_repair.py`, `test_repair_service.py`, `test_api_repairs.py`. |
| `FR-006` | Propose repairs | `PASS` | `test_api_repairs.py`, `repairs.test.tsx` (no auto-apply/auto-execute). |
| `FR-007` | Validate outcomes | `PASS` | `test_verifier.py`, `test_verifier_security.py`, `test_outcome_integration.py`, `test_api_verification.py`, `test_functional_acceptance.py`, `verification.test.tsx`. |
| `FR-008` | Human approval | `PARTIAL` | `test_approval.py`, `test_durable_approval.py`, `test_api_repairs.py`, `test_reliability_acceptance.py`, `repairs.test.tsx` (mocked UI). Live browser UI post-restart recovery (`REP-UI-R01`) remains unautomated. |
| `FR-009` | Version workflows | `PASS` | `test_revision_service.py`, `test_api_revision_management.py`, `test_api_promoted_execution.py`, `test_functional_acceptance.py`, `revisions.test.tsx`. |
| `FR-010` | Rollback workflows | `PASS` | `test_security_test003.py` (`REV-R01` mandatory CAS binding), `test_functional_acceptance.py` (post-rollback run binding), `revisions.test.tsx`. |
| `FR-011` | Monitor execution | `PASS` | `test_api_audit.py`, `job-polling.test.tsx` (`EXEC-UI-R03` logout/switch/401), `audit.test.tsx`, `app.test.tsx`. |
| `FR-012` | Enforce permissions | `PARTIAL` | `test_api_security.py`, `test_authorization.py`, `test_safety_matrix.py`, `test_api_artifacts.py`, `artifacts.test.tsx` (`ART-R03`). `NTV-064` (`2` symlink tests skipped on Windows) and `ART-R01` / `ART-R04` remain open. |

## 2. Nonfunctional Requirements Acceptance Matrix (`NFR-01`–`NFR-07`)

| ID | Quality Area | Status | Evidence & Remaining Gap |
|---|---|---|---|
| `NFR-01` | Local-first & AI independence | `PASS` | `test_runtime_independence.py`, `test_network_isolation.py`, `SettingsPage`. |
| `NFR-02` | Reliability, performance & recovery | `PARTIAL` | `test_reliability_acceptance.py` (`EXE-R01` child PID, `EXE-R02` recovery + `ORPHANED_LOCKED`, `PRAGMA` checks, baseline timings). Direct Chromium descendant PID enumeration (`EXE-R01`), PID start-time identity (`EXE-R02`), and unapproved candidate thresholds remain open. |
| `NFR-03` | Usability & accessibility | `PARTIAL` | `test_frontend_usability.py` (45/45 viewport checks, mobile drawer, `Escape`, landmarks, `0` positive tabindex, `0` post-login console errors). Run-detail/proposal-detail narrow checks and full WCAG 2.2 AA audit (`DEP-010`) remain open. |
| `NFR-04` | Compatibility & reproducibility | `PARTIAL` | `pip check`, `test_ops_scripts.py` (`OPS-R01`), `232` Python + `6` Node + `30` Vitest passed on Windows (`Python 3.14.7`, `Node 24.21.0`). Non-Windows platforms unsupported. |
| `NFR-05` | Security & privacy | `PARTIAL` | Auth, CSRF, Option B, `REV-R01`, `ART-R03`, audit redaction passed; `ART-R01`, `ART-R04` (`O_NOFOLLOW` absent on Windows), and `NTV-064` (`WinError 1314`) remain open. |
| `NFR-06` | Auditability & data integrity | `PASS` | `test_api_audit.py`, `test_database_migration.py`, `test_persistence_integration.py`, `test_reliability_acceptance.py`. |
| `NFR-07` | Maintainability & engineering quality | `PASS` | `typecheck`, `lint`, `pip check`, `vite build`, and `268` distinct passing test cases. |

## 3. Preserved Formal Governance Blockers
`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002` remain open and preserved.
