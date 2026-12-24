# TEST-002 — Functional and Non-Functional Acceptance Testing

- **Task:** `TEST-002` (Phase 005 — Test)
- **Date:** 2026-12-23
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `d66cff4` (`d66cff4280f1ade96d54b207377f3ad8e57ab257`)
- **Database Schema:** `0.2.0` (preserved; no schema changes)
- **Codex Model / Effort:** Not exposed by the current Codex integration (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Focused Acceptance Validation Results (Observed)
- **`.\.venv\Scripts\python.exe -m pip check`:** `No broken requirements found.` (exit `0`)
- **Focused Backend Acceptance (`task-1632`, 8 existing API modules):** `13 passed` (`test_api_workflows.py` 3, `test_api_runs.py` 3, `test_api_repairs.py` 2, `test_api_verification.py` 1, `test_api_revision_management.py` 1, `test_api_promoted_execution.py` 1, `test_api_artifacts.py` 1, `test_api_audit.py` 1). *(Initial `test_functional_acceptance.py` in `task-1632` failed on test-setup args before fix.)*
- **New Functional Acceptance (`.\.venv\Scripts\python.exe -m pytest tests/test_functional_acceptance.py -v`, `task-1657`):** `1 passed in 51.26s` (exit `0`) — validates Option B promoted-revision reuse + fresh `VERIFIED` check, immutable `v2` history across rollback to `v1`, post-rollback run binding to `v1` + `VERIFIED` on V1, and `REVISION_PROMOTED` / `REVISION_ROLLED_BACK` / `VERIFICATION_COMPLETED` audit events.
- **Frontend Validation (`frontend/`, `task-1662`):**
  - `npm run typecheck`: exited `0`
  - `npm run lint`: exited `0`
  - `npm run test:run`: `11` files, `27 passed` (`64.81s`, exit `0`; includes `SettingsPage` scope/limitations and `NotFoundPage` 404 route assertions in `frontend/src/test/app.test.tsx`).

## 2. P0 & Functional Requirements Acceptance Matrix (`ACCEPTANCE_CRITERIA.md` Vocabulary)

| Req ID | P0 / Capability | Status | Observed Evidence & Boundaries |
|---|---|---|---|
| `FR-001` | `P0-01` Browser Recording | `PARTIAL` | `tests/extension/recorder.test.mjs` (`6/6` baseline), `test_extension_integration.py`, `test_integration_e2e.py` (V1 `COMPLETED`). Full continuous MV3 export-to-`VERIFIED`-to-rollback (`REC-R02`) deferred to `TEST-004`. |
| `FR-002` | `P0-02`, `P0-03` Workflow Creation & Management | `PASS` | `test_api_workflows.py` (`3/3` passed: import, `200` duplicate idempotency, `409` conflict, pagination, detail, restart persistence), `workflow-import.test.tsx` (`3/3`), `workflows.test.tsx` (`2/2`), `dashboard.test.tsx` (`3/3`). Open governance gap on arbitrary step editing preserved. |
| `FR-003` | `P0-04` Deterministic Execution | `PASS` | `test_api_runs.py` (`3/3` passed: V1 `COMPLETED`, V2 `FAILED`, concurrency/validation), `executions.test.tsx` (`3/3`: confirmation, no auto-retry, `ACTIONS_COMPLETED != VERIFIED`). |
| `FR-004` | `P0-06` Failure Detection | `PASS` | `test_api_runs.py` (`LOCATOR_NOT_FOUND` on V2 `#export-csv`), `executions.test.tsx` (failure & repair eligibility UI). |
| `FR-005` | `P0-07` Alternative Discovery | `PASS` | Covered in `test_api_repairs.py` (`2/2` passed) and `BUILD-012` full baseline (`test_repair.py`, `test_repair_service.py`). |
| `FR-006` | `P0-08` Repair Proposals | `PASS` | `test_api_repairs.py` (`2/2` passed: bounded proposal without auto-apply, deny leaves workflow unchanged), `repairs.test.tsx` (`2/2`). |
| `FR-007` | `P0-09` Outcome Verification | `PASS` | `test_api_verification.py` (`1/1` passed: `VERIFIED`, wrong-output `NOT_VERIFIED`, tampered rejection), `test_functional_acceptance.py` (`1/1`: fresh `VERIFIED` after Option B reuse), `verification.test.tsx` (`2/2`). |
| `FR-008` | `P0-10` Human Approval | `PARTIAL` | `test_api_repairs.py` (`2/2` passed: explicit `APPROVE`/`DENY`, replay rejection), `repairs.test.tsx` (`2/2`). Consumed/expired/restart-invalidated UI rejection (`REP-UI-R01`) and Option B security matrix assigned to `TEST-003` / `TEST-005`. |
| `FR-009` | `P0-11` Workflow Versioning | `PASS` | `test_api_revision_management.py` (`1/1`), `test_api_promoted_execution.py` (`1/1`), `test_functional_acceptance.py` (`1/1`: `v1` & `v2` preserved immutable), `revisions.test.tsx` (`1/1`). |
| `FR-010` | `P0-11` Rollback | `PARTIAL` | `test_functional_acceptance.py` (`1/1` passed: rollback to `v1`, `v2` preserved, subsequent run binds to `v1` & verifies `VERIFIED`), `revisions.test.tsx` (`1/1`). Direct API optional `expected_active_revision_id` binding (`REV-R01`) assigned to `TEST-003`. |
| `FR-011` | `P0-05` Execution Monitoring & Audit | `PARTIAL` | `test_api_audit.py` (`1/1`), `test_functional_acceptance.py` (`1/1`), `job-polling.test.tsx` (`2/2`), `audit.test.tsx` (`1/1`), `app.test.tsx` (`7/7` incl. `SettingsPage` scope & `NotFoundPage` 404). Logout-mid-poll cancellation (`EXEC-UI-R03`) assigned to `TEST-005`. |
| `FR-012` | `P0-12` Permissions & Security Boundaries | `PARTIAL` | `test_api_artifacts.py` (`1/1`), `artifacts.test.tsx` (`1/1`), `app.test.tsx` (`7/7`). Full negative security matrix (`REV-R01`, `ART-R03`, `REP-UI-R01`, `NTV-064`) assigned to `TEST-003`. |

## 3. Nonfunctional Requirements Acceptance Matrix (`NFR-01`–`NFR-07`)

| NFR ID | Quality Area | Status | Observed Evidence & Next-Task Scope |
|---|---|---|---|
| `NFR-01` | Local-first & AI Independence | `PASS` | Loopback `127.0.0.1` operation verified in `test_functional_acceptance.py` & `SettingsPage` (`app.test.tsx`); runtime AI independence baseline preserved. |
| `NFR-02` | Reliability, Performance & Recovery | `NOT RUN` | Latency benchmarks, worker timeout/interrupted recovery, `EXEC-UI-R03`, and `start-local.ps1`/`stop-local.ps1` assigned to `TEST-005`. |
| `NFR-03` | Usability & Accessibility | `NOT RUN` | Responsive viewports (`1440x900`, `1280x800`, `390x844`) and keyboard/ARIA accessibility audit assigned to `TEST-006`. |
| `NFR-04` | Compatibility & Reproducibility | `PARTIAL` | `pip check` clean; `typecheck`/`lint`/`test:run` passed on Windows (`Python 3.14.7`, `Node 24.21.0`). Clean-env & startup script check in `TEST-005`. |
| `NFR-05` | Security & Privacy | `PARTIAL` | Functional auth/CSRF/artifact/approval paths passed; dedicated security & negative matrix (`REV-R01`, `ART-R03`, `NTV-064`) assigned to `TEST-003`. |
| `NFR-06` | Auditability & Data Integrity | `PASS` | `test_api_audit.py` (`1/1`), `test_functional_acceptance.py` (`1/1`: immutable revisions + promotion/rollback/verification audit events). |
| `NFR-07` | Maintainability & Engineering Quality | `PASS` | `typecheck`, `lint`, `pip check`, and focused suites exited `0`; full final regression assigned to `TEST-007`. |

## 4. Preserved Blockers & Limitations
Formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) and platform/evidence limitations (`NTV-064`, `ART-R01`, `EXE-R01/R02`, `WF-R01`–`WF-R04`, `UI-R01`–`UI-R04`, `EXEC-UI-R03`, `REP-UI-R01`, `REV-R01`, `ART-R03`, `REC-R02`, `EVD-R01`) remain open and preserved.
