# MANORAX — Phase 004 Implementation Handover & Backlog

**Status:** Ready for Phase 004 (`BUILD-001`–`BUILD-012`) under `DEC-002-01`–`DEC-002-03`.  
**Baseline:** `feat/manorax-mvp` at `fecd79e`.  
**Formal Governance:** `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, and `NTV-064` remain open.

---

## 1. Prioritized Phase 004 Implementation Backlog

| ID | Objective | Deps | Proposed Files | Reused Modules | Effort / Codex |
|---|---|---|---|---|---|
| `BUILD-001` | FastAPI foundation, config, lifespan, `/health` | `—` | `manorax/api/{__init__.py,config.py,app.py,errors.py,routers/system.py}`, `tests/test_api_health.py` | `database.py`, `store.py` | 1.5h / Medium |
| `BUILD-002` | Local security (`Host`/`Origin`/CORS/`X-Manorax-Token`/body limit) | `BUILD-001` | `manorax/api/security.py`, `tests/test_api_security.py` | `—` | 1.5h / High |
| `BUILD-003` | Workflow import, list, detail, revision APIs + `ManoraxStore` read queries | `BUILD-001`, `002` | `manorax/api/routers/workflows.py`, `manorax/api/schemas.py`, `manorax/store.py`, `tests/test_api_workflows.py` | `generator.py`, `schemas.py` | 2.0h / Medium |
| `BUILD-004` | DB `0.2.0` migration (`application_jobs`, `execution_reservations`), `ExecutionWorker`, run APIs | `BUILD-002`, `003` | `manorax/database.py`, `manorax/db_models.py`, `manorax/services/worker.py`, `manorax/api/routers/runs.py`, `tests/test_api_runs.py` | `executor.py`, `verifier.py` | 2.5h / High |
| `BUILD-005` | Repair proposal & `APPROVE`/`DENY` + execute APIs | `BUILD-004` | `manorax/api/routers/repairs.py`, `manorax/services/orchestrator.py`, `tests/test_api_repairs.py` | `repair.py`, `approval.py` | 2.5h / High |
| `BUILD-006` | Verify, promote, rollback, audit, dashboard, & artifact download APIs | `BUILD-004`, `005` | `manorax/api/routers/audit.py`, `tests/test_api_revisions.py`, `tests/test_api_artifacts.py` | `verifier.py`, `revision_service.py` | 2.0h / Medium |
| `BUILD-007` | Option B (`DEC-002-01`) promoted-revision authorization & 17 tests | `BUILD-004`, `006` | `manorax/services/authorization.py`, `manorax/executor.py`, `manorax/store.py`, `tests/test_option_b.py` | `executor.py`, `store.py`, `revision_service.py` | 2.5h / High |
| `BUILD-008` | React + Vite + TS + Tailwind + shadcn/ui shell & typed API client | `BUILD-001`, `002` | `frontend/{package.json,vite.config.ts,src/api/client.ts,src/types/api.ts,src/App.tsx}` | `—` | 1.5h / Medium |
| `BUILD-009` | Dashboard, Import, Workflow List & Detail UI | `BUILD-003`, `008` | `frontend/src/pages/{DashboardOverview,SessionImportPage,WorkflowListPage,WorkflowDetailPage}.tsx` | `—` | 2.5h / Medium |
| `BUILD-010` | Run History/Detail, Failure & Repair Review (`APPROVE`/`DENY`) UI | `BUILD-004`, `005`, `009` | `frontend/src/pages/{RunHistoryPage,RunDetailPage,RepairReviewPage}.tsx` | `—` | 2.5h / Medium |
| `BUILD-011` | Verification, Promotion, Rollback, Audit & Artifact Download UI | `BUILD-006`, `010` | `frontend/src/pages/AuditHistoryPage.tsx`, `frontend/src/components/{VerificationCard,RevisionHistory}.tsx` | `—` | 2.0h / Medium |
| `BUILD-012` | `scripts/start-app.ps1`, full Playwright UI-to-Chromium E2E, & regression | `BUILD-001`–`011` | `scripts/start-app.ps1`, `tests/test_app_e2e.py` | `fixture/`, `tests/` | 2.5h / High |

*(Suggested commit messages: `feat(api): BUILD-001 ...` through `test(e2e): BUILD-012 ...`.)*

---

## 2. Executable Acceptance Criteria (`APP-AC-001`–`APP-AC-030`)

| ID | Criterion (Given / When / Then) | BUILD | Proposed Test |
|---|---|---|---|
| `APP-AC-001` | Given clean DB, When FastAPI starts on `127.0.0.1:8000`, Then `/api/v1/health` returns `200` and schema `0.2.0`. | `001` | `test_api_health.py` |
| `APP-AC-002` | Given missing/wrong `X-Manorax-Token`, When calling protected GET/POST, Then `401` is returned. | `002` | `test_api_security.py` |
| `APP-AC-003` | Given valid DB state, When `GET /api/v1/dashboard` with token, Then summary counts return `200`. | `006`, `009` | `test_api_workflows.py` |
| `APP-AC-004` | Given valid 4-event MV3 JSON, When `POST /workflows/import`, Then `201` + `w01-report-download:v1` persisted. | `003` | `test_api_workflows.py` |
| `APP-AC-005` | Given invalid/3-event/malformed JSON, When `POST /workflows/import`, Then `400/422` and nothing persisted. | `003` | `test_api_workflows.py` |
| `APP-AC-006` | Given active V1 workflow, When `POST /workflows/{id}/runs`, Then V1 completes (`ACTIONS_COMPLETED`) and auto-verifies (`VERIFIED`). | `004` | `test_api_runs.py` |
| `APP-AC-007` | Given V2 fixture, When V1 workflow runs, Then `FAILED` with `LOCATOR_NOT_FOUND` and `not_dispatched`. | `004` | `test_api_runs.py` |
| `APP-AC-008` | Given eligible V2 failure, When `POST /runs/{id}/repair-proposals`, Then `RepairProposal` (`100/100`) persists. | `005` | `test_api_repairs.py` |
| `APP-AC-009` | Given `AWAITING_APPROVAL` proposal, When `POST /decision` `APPROVE` + `POST /execute`, Then repaired run completes (`ACTIONS_COMPLETED`). | `005` | `test_api_repairs.py` |
| `APP-AC-010` | Given `AWAITING_APPROVAL` proposal, When `POST /decision` `DENY`, Then `execute` returns `403` and zero browser dispatch. | `005` | `test_api_repairs.py` |
| `APP-AC-011` | Given repaired run, When `POST /execute` completes, Then `RunResult` records `repair_proposal_id` and `approval_id`. | `005` | `test_api_repairs.py` |
| `APP-AC-012` | Given repaired run `ACTIONS_COMPLETED`, When auto-verified, Then `VerificationResult` is `VERIFIED` and `promotion_eligible=True`. | `006` | `test_api_revisions.py` |
| `APP-AC-013` | Given `VERIFIED` candidate, When `POST /promote`, Then `v2` becomes active and `v1` hash remains unchanged. | `006` | `test_api_revisions.py` |
| `APP-AC-014` | Given promoted `v2` under Option B, When `POST /workflows/{id}/runs`, Then executes without new nonce and auto-verifies `VERIFIED`. | `007` | `test_option_b.py` |
| `APP-AC-015` | Given forged/client-supplied Option B flag, When `execute_workflow` called, Then `BLOCKED` (`APPROVAL_REQUIRED`). | `007` | `test_option_b.py` |
| `APP-AC-016` | Given rolled-back `v2`, When attempting stale Option B execution, Then `BLOCKED` (`APPROVAL_REQUIRED`). | `007` | `test_option_b.py` |
| `APP-AC-017` | Given consumed approval/reservation, When replayed, Then `409` / `APPROVAL_REUSED`. | `005`, `007` | `test_option_b.py` |
| `APP-AC-018` | Given concurrent promotion/rollback vs run admission, When racing, Then reservation lock prevents stale dispatch. | `007` | `test_option_b.py` |
| `APP-AC-019` | Given `wrong-output` fixture, When executed, Then `ACTIONS_COMPLETED` + `NOT_VERIFIED` and promotion blocked. | `006` | `test_api_revisions.py` |
| `APP-AC-020` | Given promoted `v2`, When `POST /rollback` to `v1`, Then `v1` becomes active and audit records rollback. | `006` | `test_api_revisions.py` |
| `APP-AC-021` | Given lifecycle actions, When `GET /api/v1/audit`, Then ordered append-only events returned without raw nonces. | `006` | `test_api_revisions.py` |
| `APP-AC-022` | Given DB close/reopen, When restarting app, Then orphaned jobs become `OUTCOME_UNKNOWN` and valid state survives. | `004`, `006` | `test_api_runs.py` |
| `APP-AC-023` | Given bad `Host` or disallowed `Origin`, When calling API, Then `403` rejected before handler. | `002` | `test_api_security.py` |
| `APP-AC-024` | Given traversal or tampered CSV, When `GET /artifacts/{id}`, Then `403/404` rejected. | `006` | `test_api_artifacts.py` |
| `APP-AC-025` | Given active running job, When second `POST /runs` arrives, Then immediate `409 EXECUTION_BUSY`. | `004` | `test_api_runs.py` |
| `APP-AC-026` | Given worker timeout, When watchdog trips, Then `OUTCOME_UNKNOWN`, zero retry, reservation held until cleanup. | `004` | `test_api_runs.py` |
| `APP-AC-027` | Given all `BUILD-001`–`012` complete, When running `pytest tests -v` + `node --test`, Then all existing 165+ tests pass. | `012` | `test_app_e2e.py` |
| `APP-AC-028` | Given promoted `v2` hitting `LOCATOR_NOT_FOUND`, When repair attempted, Then fails closed (V2->V3 unsupported). | `007` | `test_option_b.py` |
| `APP-AC-029` | Given direct Python call `execute_workflow(cand_v2)` without approval/reservation, Then `BLOCKED` (`APPROVAL_REQUIRED`). | `007` | `test_option_b.py` |
| `APP-AC-030` | Given existing `0.1.0` DB, When `0.2.0` migration runs, Then existing rows preserved and `schema_version == "0.2.0"`. | `004` | `test_api_runs.py` |

---

## 3. Immediate `BUILD-001` Specification (Start Here)

- **Create `manorax/api/config.py`:** `AppConfig` dataclass (`host="127.0.0.1"`, `port=8000`, `db_path=Path("runtime/manorax.db")`, `artifacts_dir=Path("runtime/artifacts")`, `api_token` from `MANORAX_API_TOKEN` or `secrets.token_urlsafe(32)`).
- **Create `manorax/api/errors.py`:** `ErrorResponse` Pydantic model + FastAPI exception handlers for `HTTPException`, `RequestValidationError`, `PersistenceError`, `PersistenceConflictError`, and unhandled `Exception` (sanitized).
- **Create `manorax/api/routers/system.py`:** `GET /api/v1/health` returning `{"status": "ok", "schema_version": ...}`.
- **Create `manorax/api/app.py`:** `create_api_app(config: AppConfig | None = None) -> FastAPI` with `lifespan` calling `create_sqlite_engine`, `init_database`, attaching `ManoraxStore` to `app.state.store`, and calling `engine.dispose()` on shutdown.
- **Create `tests/test_api_health.py`:** Verify `create_api_app` lifespan, `/api/v1/health` `200`, and `engine.dispose()` on shutdown (using `uvicorn` on ephemeral loopback port + `urllib.request`, consistent with existing tests).
