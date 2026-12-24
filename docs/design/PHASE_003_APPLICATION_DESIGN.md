# MANORAX — Phase 003: Consolidated Implementation-Ready Application Design

**Status:** Phase 003 DES-008 finalized design for Phase 004 (`BUILD-001`–`BUILD-012`). Preserves formal Phase 000–002 governance gates (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`) and `NTV-064`.
**Baseline:** `feat/manorax-mvp` at `fecd79e` / `081dd0d` (`165 passed, 1 skipped` Pytest, `6/6` Node, `pip check` 0 — historical Phase 001 evidence).
**Approved Decisions:** `DEC-002-01` (Option B), `DEC-002-02` (P0 FastAPI + React), `DEC-002-03` (Accelerated Phase 003/004 engineering).

---

## 1. Application Architecture (Local-First Modular Monolith)

```text
Chrome MV3 Extension (extension/)
   └─ exports stopped 4-event JSON ──┐
                                     ▼
React + TS + Vite + Tailwind + shadcn/ui (frontend/)
   │  HTTP loopback + X-Manorax-Token (in-memory session)
   ▼
FastAPI Control Plane (manorax/api/)  [127.0.0.1:8000]
   ├─ Security Middleware (Host, Origin, CORS, Body Limit, Session Token, No-Store)
   ├─ Application Services (manorax/services/)
   │     ├─ ApplicationOrchestrator (import, repair, verify, promote, rollback)
   │     ├─ ExecutionWorker (bounded 1-slot reservation + subprocess.Popen + Job Object)
   │     └─ AuthorizationService (Option B server-derived reservation + request token)
   ▼
Existing Deterministic Core (manorax/*.py)
   ├─ schemas.py / generator.py
   ├─ execution_schemas.py / executor.py / failure_detection.py
   ├─ repair_schemas.py / repair.py / approval.py
   ├─ verification_schemas.py / verifier.py
   └─ database.py / db_models.py / store.py / revision_service.py
         │
         ▼
SQLite WAL (runtime/manorax.db, schema 0.2.0) + Isolated Run Artifacts (runtime/artifacts/<run_id>/)
```

### Proposed Python Interfaces (`manorax/api/` & `manorax/services/`)
- `manorax/api/config.py`: `AppConfig(host: str = "127.0.0.1", port: int = 8000, db_path: Path = Path("runtime/manorax.db"), artifacts_dir: Path = Path("runtime/artifacts"), dev_origins: tuple[str, ...] = ("http://127.0.0.1:5173", "http://localhost:5173"), bootstrap_ttl_seconds: int = 120, session_ttl_seconds: int = 28800, execution_timeout_seconds: int = 30)`
- `manorax/api/app.py`: `create_api_app(config: AppConfig | None = None) -> FastAPI` with `lifespan` initializing SQLite `0.2.0`, generating single-use `bootstrap_code`, recovering orphaned reservations as `OUTCOME_UNKNOWN`, and calling `ExecutionWorker.shutdown()` + `engine.dispose()` on exit.
- `manorax/services/worker.py`: `ExecutionWorker` (`submit_run(...) -> ApplicationJob`, `get_job(job_id)`, `shutdown()`).
- `manorax/services/authorization.py`: `AuthorizationService.issue_promoted_reservation(store, workflow_id, policy, outcome_spec, session_id) -> tuple[str, str]`.

---

## 2. Existing Core Interface Integration Map

- `load_recorder_session_json(raw_json)` & `generate_workflow(session_input)` (`manorax/generator.py`) -> `POST /api/v1/workflows/import`.
- `ManoraxStore` (`manorax/store.py`) -> `save_initial_workflow`, `save_candidate_revision`, `get_workflow_revision`, `get_active_revision`, `record_run_result`, `get_trusted_run`, `save_repair_proposal`, `record_abstention`, `save_verification_result`, `list_audit_events`, `run_registry` (`DurableRunRegistry`), `approval_store` (`DurableApprovalStore`). *(Phase 004 adds read queries: `list_workflows`, `list_revisions`, `list_runs`, `get_repair_proposal`, `get_verification_result`.)*
- `execute_workflow(...)` (`manorax/executor.py`) -> invoked ONLY inside the isolated subprocess worker.
- `discover_v2_candidates(...)` & `evaluate_and_propose_repair(...)` (`manorax/repair.py`) -> `POST /api/v1/runs/{run_id}/repair-proposals`.
- `verify_run_outcome(...)` (`manorax/verifier.py`) -> invoked automatically after `ACTIONS_COMPLETED` in `ExecutionWorker`, and via `POST /api/v1/runs/{run_id}/verify`.
- `promote_verified_candidate(...)` & `rollback_active_revision(...)` (`manorax/revision_service.py`) -> `POST /api/v1/workflows/{id}/promote` and `/rollback`.

---

## 3. REST API Contract (`/api/v1`)

### Consistent Error Envelope (`manorax/api/errors.py`)
```json
{
  "error_code": "EXECUTION_BUSY | VALIDATION_ERROR | AUTHORIZATION_FAILED | NOT_FOUND | CONFLICT | INTERNAL_ERROR",
  "message": "Sanitized human-readable summary",
  "request_id": "req-...",
  "details": ["optional bounded field diagnostics"]
}
```
All responses set `Cache-Control: no-store, Pragma: no-cache` and `X-Content-Type-Options: nosniff`. No stack traces, raw nonces, bootstrap codes, or host paths are returned.

### Endpoints (18 Core + 2 Auth Lifecycle)

| Method & Path | Request DTO | Response DTO | Status | Core Integration / Tx Ownership |
|---|---|---|---|---|
| `GET /api/v1/health` | `—` | `HealthResponse` (`status`, `schema_version`) | `200` | Public non-sensitive readiness. |
| `POST /api/v1/auth/bootstrap` | `BootstrapRequest` (`bootstrap_code: str`) | `SessionResponse` (`session_token`, `expires_at`) | `200`, `401/403` | `COR-003-01`: atomic single-use `bootstrap_code` -> session. |
| `POST /api/v1/auth/logout` | `—` | `LogoutResponse` (`status: "invalidated"`) | `200`, `401` | Invalidates current `X-Manorax-Token` session. |
| `GET /api/v1/dashboard` | `—` | `DashboardSummary` | `200`, `401` | Read-only `ManoraxStore` queries. |
| `POST /api/v1/workflows/import` | `ImportRecordingRequest` (`session: dict`) | `WorkflowDetailResponse` | `201`, `400/401/409/422` | `generate_workflow` + `save_initial_workflow` (single Tx). |
| `GET /api/v1/workflows` | `—` | `list[WorkflowSummary]` | `200`, `401` | `ManoraxStore.list_workflows`. |
| `GET /api/v1/workflows/{workflow_id}` | `—` | `WorkflowDetailResponse` | `200`, `401/404` | `get_active_revision` + `get_workflow_revision`. |
| `GET /api/v1/workflows/{workflow_id}/revisions` | `—` | `list[RevisionSummary]` | `200`, `401/404` | `ManoraxStore.list_revisions`. |
| `POST /api/v1/workflows/{workflow_id}/runs` | `ExecuteWorkflowRequest` (`confirm_execution: Literal[True]`) | `ExecutionJobResponse` (`job_id`, `run_id`, `status`) | `202`, `401/403/404/409` | `COR-003-02/03`: single-slot reservation + Option B if `v > 1`. |
| `GET /api/v1/runs` | `—` | `list[RunSummary]` | `200`, `401` | `ManoraxStore.list_runs`. |
| `GET /api/v1/runs/{run_id}` | `—` | `RunDetailResponse` (`job_status`, `run_result`, `verification_result`) | `200`, `401/404` | Polled every `1000ms` while `QUEUED`/`RUNNING`. |
| `POST /api/v1/runs/{run_id}/repair-proposals` | `—` | `RepairEvaluationResult` | `201/200`, `400/401/404/409` | `discover_v2_candidates` + `evaluate_and_propose_repair`. |
| `GET /api/v1/repair-proposals/{proposal_id}` | `—` | `RepairProposal` | `200`, `401/404` | `ManoraxStore.get_repair_proposal`. |
| `POST /api/v1/repair-proposals/{proposal_id}/decision` | `ApprovalDecisionRequest` (`decision: "APPROVE"\|"DENY"`) | `ApprovalSummaryResponse` (never raw nonce) | `201`, `400/401/404` | `approval_store.issue_decision` (raw nonce stays server-side). |
| `POST /api/v1/repair-proposals/{proposal_id}/execute` | `ExecuteProposalRequest` (`approval_id: str`) | `ExecutionJobResponse` | `202`, `401/403/404/409` | Single-slot reservation + atomic approval consumption before spawn. |
| `POST /api/v1/runs/{run_id}/verify` | `—` | `VerificationResult` | `200`, `400/401/404/409` | `verify_run_outcome` + `save_verification_result`. |
| `POST /api/v1/workflows/{workflow_id}/promote` | `PromoteRequest` (`candidate_revision_id`, `verification_id`, `expected_active_revision_id`) | `RevisionSummary` | `200`, `400/401/409` | Reservation-locked `promote_verified_candidate`. |
| `POST /api/v1/workflows/{workflow_id}/rollback` | `RollbackRequest` (`target_revision_id`, `reason`) | `RevisionSummary` | `200`, `400/401/409` | Reservation-locked `rollback_active_revision`. |
| `GET /api/v1/audit` | `workflow_id: str \| None` | `list[AuditEventResponse]` | `200`, `401` | `list_audit_events` (credentials/nonces redacted). |
| `GET /api/v1/runs/{run_id}/artifacts/{artifact_id}` | `—` | `text/csv` | `200`, `401/403/404` | `COR-003-04`: same-handle bounded read + SHA-256 check. |

---

## 4. `COR-003-01` — Secure Local Session Bootstrap & API Security

- **No `<meta>` Token Injection:** Replaced HTML `<meta>` token injection and unauthenticated bootstrap endpoints with an owner-controlled terminal bootstrap flow.
- **Bootstrap & Session Lifecycle:**
  1. At startup, FastAPI generates `bootstrap_code = secrets.token_urlsafe(32)`, stores `sha256(bootstrap_code)` in memory (`ttl=120s`, `consumed=False`), and prints it once to the local terminal (never written to logs, URLs, or audit).
  2. Browser submits `POST /api/v1/auth/bootstrap` with `{ "bootstrap_code": "..." }`. Under `threading.Lock`, server validates hash + expiry + unconsumed state, marks `consumed=True`, issues `session_token = secrets.token_urlsafe(32)` (`sha256` stored server-side, `ttl=8h`), and returns `{ session_token, expires_at }`.
  3. React stores `session_token` **in memory only** (never `localStorage`/`sessionStorage`/URLs) and sends it in `X-Manorax-Token` on every protected `GET` and `POST`. `POST /api/v1/auth/logout` invalidates the session.
- **Origin, Host, CORS, DNS Rebinding:** `127.0.0.1:8000` bind; `Host` must be `127.0.0.1:8000` or `localhost:8000`; `Origin` (when present, or required on `POST` if browser `Sec-Fetch-Site` is present) must match same-origin `127.0.0.1:8000` or dev `127.0.0.1:5173`/`localhost:5173` (`allow_credentials=False`). Max request body: `256 KiB`.

---

## 5. `COR-003-02` — Bounded Subprocess Worker, Timeouts & Crash Recovery

- **Subprocess Worker with Windows Process-Tree Containment:** Because `ThreadPoolExecutor` cannot terminate a hung Playwright/Chromium process, `ExecutionWorker` runs each execution in a bounded single-slot `subprocess.Popen` (`manorax.services.worker_runner`) attached to a Windows Job Object (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, with `taskkill /F /T /PID <pid>` fallback).
- **Admission & Deadlines:** Maximum `1` active reservation (`409 EXECUTION_BUSY` immediately for concurrent requests). Playwright timeouts (`preflight=1000ms`, `action=3000ms`) plus overall worker deadline (`30s`).
- **Timeout & Shutdown Semantics:** On deadline expiry or graceful shutdown, `ExecutionWorker` kills the process tree and waits (`proc.wait(timeout=5)`) to confirm OS termination **before** updating `application_jobs` and `execution_reservations` to `OUTCOME_UNKNOWN`. Never releases a reservation solely because a timer fired; if termination cannot be confirmed, the reservation remains `ORPHANED_LOCKED` blocking new runs until controlled recovery.
- **Startup Crash Recovery:** On lifespan startup, any `QUEUED`/`RUNNING` job or `RESERVED` reservation from a prior crash is transitioned to `OUTCOME_UNKNOWN` / `ORPHANED` (never auto-retried).

---

## 6. `COR-003-03` — Option B (`DEC-002-01`) Authorization Enforcement

- **Reservation + Request-Bound Authorization Token:** A reservation row alone does not authorize execution. `AuthorizationService.issue_promoted_reservation` runs inside `BEGIN IMMEDIATE`, verifies all 13 Option B conditions (active revision == `PROMOTED`, `workflow_hash` matches, valid `RepairProposal`, valid `APPROVE` + consumed `Approval`, `ACTIONS_COMPLETED` run, `VERIFIED` + `promotion_eligible=True` + `policy_hash` + `outcome_spec_hash`), generates a single-use `request_auth_token = secrets.token_urlsafe(24)`, and inserts `execution_reservations` (`auth_mode="PROMOTED_OPTION_B"`, `auth_token_digest=sha256(token)`, `consumed=0`, `expires_at=now+60s`).
- **Executor-Level Atomic Consumption:** `execute_workflow` requires for any `version > 1` or `#download-report` workflow either a valid unconsumed `ApprovalRecord` OR `(reservation_id, request_auth_token, store)`. Inside a short `BEGIN IMMEDIATE` transaction (never held during browser execution), `execute_workflow` verifies `workflows.active_revision_id == reservation.revision_id` and atomically executes `UPDATE execution_reservations SET consumed=1 WHERE reservation_id=? AND consumed=0 AND auth_token_digest=? AND workflow_hash=? AND policy_hash=?` (`rowcount == 1`), failing closed (`BLOCKED` / `APPROVAL_REQUIRED`) otherwise.
- **Synchronization:** `promote_verified_candidate` and `rollback_active_revision` also check `execution_reservations` (`status='RESERVED'`) inside `BEGIN IMMEDIATE` and reject concurrent updates (`409`). Previously consumed `ApprovalRecord`s remain permanently `consumed=1`. Every subsequent Option B run is automatically verified by `verify_run_outcome`. V2->V3 repair remains unsupported and fails closed.

---

## 7. `COR-003-04` — Artifact Filesystem Security

`GET /api/v1/runs/{run_id}/artifacts/{artifact_id}`:
1. Looks up `(run_result, run_dir)` from `DurableRunRegistry` (`execution_runs`).
2. Validates `_validate_safe_relative_csv_path(artifact.relative_path, run_dir)` (rejects absolute paths, `..`, `/`/`\`, `:`, Windows device names, non-`.csv`, symlinks, and `FILE_ATTRIBUTE_REPARSE_POINT`).
3. Opens a **single file handle** (`open(safe_path, "rb")`), verifies `os.fstat(fd)` (`stat.S_ISREG(st.st_mode)` and `st.st_size <= MAX_ARTIFACT_BYTES`), reads `<= MAX_ARTIFACT_BYTES + 1` bytes from that same handle, verifies `len(raw_bytes) == artifact.size_bytes` and `sha256(raw_bytes) == artifact.sha256`, and serves those exact validated in-memory bytes (`text/csv; charset=utf-8`, `X-Content-Type-Options: nosniff`, `Cache-Control: no-store`). Never reopens the path after validation. Preserves `NTV-064`.

---

## 8. `COR-003-05` — Database Migration Integrity (`0.1.0` -> `0.2.0`)

Preserves all 10 existing tables (`schema_meta`, `workflows`, `workflow_revisions`, `execution_runs`, `step_results`, `artifacts`, `repair_proposals`, `approvals`, `verification_results`, `audit_events`) inside a single `BEGIN IMMEDIATE` additive migration:
- **`application_jobs`:** `job_id` PK (`String(64)`), `job_type` (`String(32)`), `workflow_id` FK -> `workflows.workflow_id` (`RESTRICT`), `run_id` nullable FK -> `execution_runs.run_id`, `proposal_id` nullable FK -> `repair_proposals.proposal_id`, `status` (`CHECK IN ('QUEUED','RUNNING','COMPLETED','FAILED','OUTCOME_UNKNOWN')`), `error_code` (`String(64)` nullable), `created_at`, `updated_at`; index `ix_jobs_status`.
- **`execution_reservations`:** `reservation_id` PK (`String(64)`), `workflow_id` FK -> `workflows.workflow_id` (`RESTRICT`), `revision_id` FK -> `workflow_revisions.revision_id` (`RESTRICT`), `auth_mode` (`CHECK IN ('V1_ORIGINAL','SINGLE_USE_APPROVAL','PROMOTED_OPTION_B')`), `approval_id` nullable FK -> `approvals.approval_id`, `auth_token_digest` nullable (`String(64)`), `consumed` (`Boolean`, default `False`), `worker_pid` (`Integer` nullable), `status` (`CHECK IN ('RESERVED','COMPLETED','ORPHANED','ORPHANED_LOCKED')`), `created_at`, `expires_at`; partial unique index `uq_one_active_reservation_per_workflow` on `(workflow_id) WHERE status IN ('RESERVED','ORPHANED_LOCKED')`.
- **Failure & Repeat Behaviour:** If `schema_version == '0.2.0'`, no-op; if `0.1.0`, creates tables/indexes and sets `schema_version = '0.2.0'`; on any error, rolls back completely; unknown versions raise `SchemaVersionError`. Never drops or recreates existing DBs.

---

## 9. React Dashboard (`frontend/`)

Routes: `/`, `/import`, `/workflows`, `/workflows/:id`, `/runs`, `/runs/:runId`, `/repairs/:proposalId`, `/audit`.
- Typed `src/api/client.ts` + `src/types/api.ts`; bootstrap modal when `session_token` is absent in memory; `1000ms` polling while `QUEUED`/`RUNNING`.
- Distinct status badges for `QUEUED`, `RUNNING`, `ACTIONS_COMPLETED`, `FAILED`, `BLOCKED`, `OUTCOME_UNKNOWN`, `VERIFIED`, `NOT_VERIFIED`.
- Repair review displays `#export-csv` -> `#download-report`, 100-pt breakdown, hard gates, explicit `Approve` / `Deny`; rollback modal warns it changes `active_revision_id` only and does not undo external actions.
