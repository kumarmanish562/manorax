# MANORAX — Phase 003: Consolidated Implementation-Ready Application Design

**Status:** Phase 003 engineering design prepared for Phase 004 (`BUILD-001`–`BUILD-012`). Preserves formal Phase 000–002 governance gates (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) and `NTV-064`.  
**Baseline:** `feat/manorax-mvp` at `fecd79e` (`165 passed, 1 skipped` Pytest, `6/6` Node, `pip check` 0 — historical Phase 001 evidence).  
**Approved Decisions:** `DEC-002-01` (Option B), `DEC-002-02` (P0 FastAPI + React), `DEC-002-03` (Accelerated Phase 003/004 engineering).

---

## 1. Application Architecture (Local-First Modular Monolith)

```text
Chrome MV3 Extension (extension/)
   └─ exports stopped 4-event JSON ──┐
                                     ▼
React + TS + Vite + Tailwind + shadcn/ui (frontend/)
   │  HTTPS/HTTP loopback + X-Manorax-Token
   ▼
FastAPI Control Plane (manorax/api/)  [127.0.0.1:8000]
   ├─ Security Middleware (Host, Origin, CORS, Body Limit, Token)
   ├─ Application Services (manorax/services/)
   │     ├─ ApplicationOrchestrator (import, repair, verify, promote, rollback)
   │     ├─ ExecutionWorker (bounded 1-slot reservation + ThreadPoolExecutor(1))
   │     └─ AuthorizationService (Option B server-derived reservation)
   ▼
Existing Deterministic Core (manorax/*.py)
   ├─ schemas.py / generator.py
   ├─ execution_schemas.py / executor.py / failure_detection.py
   ├─ repair_schemas.py / repair.py / approval.py
   ├─ verification_schemas.py / verifier.py
   └─ database.py / db_models.py / store.py / revision_service.py
         │
         ▼
SQLite WAL (runtime/manorax.db) + Isolated Run Artifacts (runtime/artifacts/<run_id>/)
```

### Repository Structure (Proposed for Phase 004)
- `manorax/api/`: `__init__.py`, `config.py`, `app.py`, `security.py`, `schemas.py`, `errors.py`, `routers/` (`system.py`, `workflows.py`, `runs.py`, `repairs.py`, `audit.py`).
- `manorax/services/`: `__init__.py`, `orchestrator.py`, `worker.py`, `authorization.py`.
- `frontend/`: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/api/client.ts`, `src/types/api.ts`, `src/pages/*`, `src/components/*`.
- `scripts/start-app.ps1`: Local startup script for backend + frontend.

---

## 2. Existing Core Interface Integration Map

- `load_recorder_session_json(raw_json)` & `generate_workflow(session_input)` (`generator.py`) -> `POST /api/v1/workflows/import`.
- `ManoraxStore` (`store.py`) -> `save_initial_workflow`, `save_candidate_revision`, `get_workflow_revision`, `get_active_revision`, `record_run_result`, `get_trusted_run`, `save_repair_proposal`, `record_abstention`, `save_verification_result`, `list_audit_events`, `run_registry` (`DurableRunRegistry`), `approval_store` (`DurableApprovalStore`). *(Requires adding read queries: `list_workflows`, `list_revisions`, `list_runs`, `get_repair_proposal`, `get_verification_result`.)*
- `execute_workflow(...)` (`executor.py`) -> called ONLY inside `ExecutionWorker` off the asyncio event loop.
- `discover_v2_candidates(...)` & `evaluate_and_propose_repair(...)` (`repair.py`) -> `POST /api/v1/runs/{run_id}/repair-proposals`.
- `verify_run_outcome(...)` (`verifier.py`) -> invoked automatically after `ACTIONS_COMPLETED` in `ExecutionWorker`, and via `POST /api/v1/runs/{run_id}/verify`.
- `promote_verified_candidate(...)` & `rollback_active_revision(...)` (`revision_service.py`) -> `POST /api/v1/workflows/{id}/promote` and `/rollback`.

---

## 3. REST API Contract (`/api/v1`)

### Consistent Error Envelope
All 4xx/5xx responses return `ErrorResponse`:
```json
{
  "error_code": "EXECUTION_BUSY | VALIDATION_ERROR | AUTHORIZATION_FAILED | NOT_FOUND | CONFLICT | INTERNAL_ERROR",
  "message": "Sanitized human-readable summary",
  "request_id": "req-...",
  "details": ["optional bounded field diagnostics"]
}
```
No stack traces, raw nonces, or host filesystem paths are ever returned.

### Endpoints

| Method & Path | Request DTO | Response DTO | Status Codes | Core Integration / Tx Ownership |
|---|---|---|---|---|
| `GET /api/v1/health` | `—` | `HealthResponse` (`status`, `schema_version`) | `200` | Public non-sensitive readiness (`init_database` check). |
| `GET /api/v1/dashboard` | `—` | `DashboardSummary` (counts, active status) | `200`, `401` | Read-only `ManoraxStore` queries. |
| `POST /api/v1/workflows/import` | `ImportRecordingRequest` (`session: dict`) | `WorkflowDetailResponse` | `201`, `400/409/422` | `generate_workflow` + `save_initial_workflow` (single Tx). |
| `GET /api/v1/workflows` | `—` | `list[WorkflowSummary]` | `200`, `401` | `ManoraxStore.list_workflows`. |
| `GET /api/v1/workflows/{workflow_id}` | `—` | `WorkflowDetailResponse` | `200`, `401/404` | `get_active_revision` + `get_workflow_revision`. |
| `GET /api/v1/workflows/{workflow_id}/revisions` | `—` | `list[RevisionSummary]` | `200`, `401/404` | `ManoraxStore.list_revisions`. |
| `POST /api/v1/workflows/{workflow_id}/runs` | `ExecuteWorkflowRequest` (`confirm_execution: Literal[True]`) | `ExecutionJobResponse` (`job_id`, `run_id`, `status: "QUEUED"\|"RUNNING"`) | `202`, `401/403/404/409` | Acquires single-slot `execution_reservations` (Option B if `v > 1`); dispatches worker. |
| `GET /api/v1/runs` | `—` | `list[RunSummary]` | `200`, `401` | `ManoraxStore.list_runs`. |
| `GET /api/v1/runs/{run_id}` | `—` | `RunDetailResponse` (`job_status`, `run_result`, `verification_result`) | `200`, `401/404` | Polled every `1000ms` while `QUEUED`/`RUNNING`. |
| `POST /api/v1/runs/{run_id}/repair-proposals` | `—` | `RepairEvaluationResult` | `201/200`, `400/401/404/409` | `discover_v2_candidates` + `evaluate_and_propose_repair` + persist candidate & proposal. |
| `GET /api/v1/repair-proposals/{proposal_id}` | `—` | `RepairProposal` | `200`, `401/404` | `ManoraxStore.get_repair_proposal`. |
| `POST /api/v1/repair-proposals/{proposal_id}/decision` | `ApprovalDecisionRequest` (`decision: "APPROVE"\|"DENY"`) | `ApprovalSummaryResponse` (never returns raw nonce!) | `201`, `400/401/404/409` | `approval_store.issue_decision`; stores opaque `approval_id` server-side for single-use execute. |
| `POST /api/v1/repair-proposals/{proposal_id}/execute` | `ExecuteProposalRequest` (`approval_id: str`) | `ExecutionJobResponse` | `202`, `401/403/404/409` | Acquires single-slot reservation, consumes `approval_id` atomically before browser dispatch. |
| `POST /api/v1/runs/{run_id}/verify` | `—` | `VerificationResult` | `200`, `400/401/404/409` | `verify_run_outcome` + `save_verification_result`. |
| `POST /api/v1/workflows/{workflow_id}/promote` | `PromoteRequest` (`candidate_revision_id`, `verification_id`, `expected_active_revision_id`) | `RevisionSummary` | `200`, `400/401/409` | Acquires reservation lock, calls `promote_verified_candidate`. |
| `POST /api/v1/workflows/{workflow_id}/rollback` | `RollbackRequest` (`target_revision_id`, `reason`) | `RevisionSummary` | `200`, `400/401/409` | Acquires reservation lock, calls `rollback_active_revision`. |
| `GET /api/v1/audit` | `workflow_id: str \| None` | `list[AuditEventResponse]` | `200`, `401` | `list_audit_events`. |
| `GET /api/v1/runs/{run_id}/artifacts/{artifact_id}` | `—` | `text/csv` stream | `200`, `401/403/404` | `get_trusted_run` + `_validate_safe_relative_csv_path` + same-handle read + SHA-256 check. |

---

## 4. Orchestration & Bounded Execution Admission

- **Single Active Execution:** Only `1` browser execution may run at a time. Concurrent `POST /runs` or `POST /execute` requests are immediately rejected with `409 EXECUTION_BUSY` (no unbounded submission queue).
- **Worker & Timeout Handling:** `ExecutionWorker` uses a 1-worker executor (`ThreadPoolExecutor(max_workers=1)`) with explicit `RuntimePolicy` timeouts. If a run exceeds the hard wall-clock watchdog (`30s`), the worker marks the job and run as `OUTCOME_UNKNOWN`, keeps the reservation locked until the underlying thread/Playwright `finally:` block finishes closing browser/context, and **never** automatically retries.
- **Automatic Verification:** Immediately after `execute_workflow` returns `ACTIONS_COMPLETED`, the orchestrator calls `verify_run_outcome` and `save_verification_result` before marking the application job `COMPLETED`.
- **Startup Recovery:** On FastAPI lifespan startup, any `application_jobs` or `execution_reservations` left in `QUEUED`/`RUNNING`/`RESERVED` from a prior crash are transitioned to `OUTCOME_UNKNOWN` / `ORPHANED` (never assumed clean/re-runnable without user action).

---

## 5. Option B (`DEC-002-01`) Enforcement & Synchronization

- **Server-Derived Reservation:** `ManoraxStore.acquire_promoted_reservation(workflow_id, policy, outcome_spec)` runs inside `BEGIN IMMEDIATE`, verifies all 13 Option B conditions (active revision == `PROMOTED`, `workflow_hash` matches, valid `RepairProposal` + `APPROVE` consumed `Approval`, `ACTIONS_COMPLETED` run, `VERIFIED` + `promotion_eligible=True` + matching `policy_hash` + `outcome_spec_hash`), and inserts an exclusive `execution_reservations` row (`status="RESERVED"`, `auth_mode="PROMOTED_OPTION_B"`).
- **Mutual Exclusion with Promotion/Rollback:** `promote_verified_candidate` and `rollback_active_revision` check that no active `RESERVED` row exists for `workflow_id` inside `BEGIN IMMEDIATE` before updating `active_revision_id`, eliminating the race window between authorization and browser dispatch without holding a SQLite write lock during Playwright execution.
- **Direct Executor Enforcement:** `execute_workflow` accepts `promoted_reservation_id: str | None` + `store` (and refuses any `version > 1` workflow lacking either a consumed `ApprovalRecord` or a valid server-persisted `execution_reservations` row -> `BLOCKED` / `APPROVAL_REQUIRED`).
- **Scope Limit:** V2-to-V3 repair remains unsupported and fails closed (`LOCATOR_NOT_FOUND`, `repair_eligible=False` if `original_locator != "#export-csv"`).

---

## 6. Local API Security & Artifact Access

- **Network & Headers:** Bind `127.0.0.1:8000` only. Middleware enforces `Host` in `{"127.0.0.1:8000", "localhost:8000"}` (DNS rebinding guard) and `Origin` in allowlist for browser requests (rejects missing `Origin` on `POST` if `Sec-Fetch-Site` indicates browser cross-origin, and rejects any non-allowlisted `Origin`). Dev CORS allows `http://127.0.0.1:5173` / `http://localhost:5173` (`allow_credentials=False`).
- **Session Bootstrap (`X-Manorax-Token`):** Generated via `secrets.token_urlsafe(32)` at startup.
  - *Production (same-origin):* `GET /` serves `frontend/dist/index.html` with `<meta name="manorax-token" content="...">` injected in memory (no public JSON bootstrap endpoint).
  - *Development:* `scripts/start-app.ps1` passes the same generated token to `MANORAX_API_TOKEN` and `VITE_MANORAX_TOKEN`.
  - All `/api/v1/*` endpoints (except `GET /api/v1/health`) require `X-Manorax-Token`. Max request body: `256 KiB`.
- **Artifact Serving:** `GET /api/v1/runs/{run_id}/artifacts/{artifact_id}` looks up `(run_result, run_dir)` from `DurableRunRegistry`, validates `_validate_safe_relative_csv_path`, reads `<= 1_048_576` bytes once, verifies `len(bytes) == artifact.size_bytes` and `sha256(bytes) == artifact.sha256`, and returns those exact validated bytes (`text/csv; charset=utf-8`, `X-Content-Type-Options: nosniff`). `NTV-064` symlink limitation remains preserved.

---

## 7. Database Migration (`0.1.0` -> `0.2.0`)

Additive, non-destructive migration preserving all 10 existing tables:
- Add `application_jobs` (`job_id` PK, `job_type`, `workflow_id`, `run_id`, `proposal_id`, `status` [`QUEUED`|`RUNNING`|`COMPLETED`|`FAILED`|`OUTCOME_UNKNOWN`], `error_code`, `created_at`, `updated_at`).
- Add `execution_reservations` (`reservation_id` PK, `workflow_id` FK, `revision_id` FK, `auth_mode` [`V1_ORIGINAL`|`SINGLE_USE_APPROVAL`|`PROMOTED_OPTION_B`], `approval_id`, `status` [`RESERVED`|`COMPLETED`|`ORPHANED`], `created_at`, `expires_at`, partial/unique active constraint per `workflow_id` where `status='RESERVED'`).
- Bump `schema_meta.schema_version` from `0.1.0` to `0.2.0` inside a single migration transaction; fail closed on unknown versions.

---

## 8. React Dashboard (`frontend/`)

Routes: `/` (`DashboardOverview`), `/import` (`SessionImportPage`), `/workflows` (`WorkflowListPage`), `/workflows/:id` (`WorkflowDetailPage`), `/runs` (`RunHistoryPage`), `/runs/:runId` (`RunDetailPage`), `/repairs/:proposalId` (`RepairReviewPage`), `/audit` (`AuditHistoryPage`).
- Typed `src/api/client.ts` attaching `X-Manorax-Token`.
- Distinct status badges for `QUEUED`, `RUNNING`, `ACTIONS_COMPLETED`, `FAILED`, `BLOCKED`, `OUTCOME_UNKNOWN`, `VERIFIED`, `NOT_VERIFIED`.
- Repair review displays `#export-csv` -> `#download-report`, 100-pt score breakdown, hard gates, explicit `Approve` / `Deny`, and never exposes raw approval nonces.
- Rollback dialog explicitly states it updates `active_revision_id` only and does not undo external browser actions.
