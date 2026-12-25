# REV-003 — Security, Authorization, Privacy and Reliability Review

- **Task:** `REV-003` (Phase 006 — Review)
- **Date:** 2026-12-24
- **Branch / Starting HEAD:** `feat/manorax-mvp` at `f3074c0` (`f3074c07eef5b636b3b383d6d813a01712d9b066`)
- **Prior Complete Regression Baseline:** `87efc61` (production source modified in `1147544`, `ea2d46b`; new complete regression required in `REV-005`)
- **Database Schema:** `0.2.0` (preserved)
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Threat Model & Trust Boundaries
- **Supported Local-First Threat Model:** Local owner (`127.0.0.1` loopback), untrusted Chrome MV3 recording exports, local HTTP frontend/Vite proxy (`5173 -> 8000`), FastAPI control plane, SQLite DB (`0.2.0`), 1-slot `ExecutionWorker` subprocess (`_WindowsJobObject`), Playwright/Chromium, controlled W-01 fixture (`127.0.0.1:8765`), and run-scoped CSV artifacts.
- **Explicit Out-of-Scope Boundaries:** Does not claim protection against a compromised host OS or privileged local filesystem tampering between pre-open validation and `os.open` (`ART-R01`), nor HTTPS transport security over loopback HTTP.

## 2. Authentication, Session, Cookie, Host/Origin, CORS & CSRF Assessment
- **Authentication (`bootstrap.py`):** `secrets.token_urlsafe(32)` single-use startup code, SHA-256 digest only (`_code_digest`), `hmac.compare_digest`, 120s TTL, max 5 failed attempts (`429 BootstrapLockedError`), atomic `_consumed`, cleared on shutdown.
- **Session & Cookie (`sessions.py`, `auth.py`, `dependencies.py`):** In-memory SHA-256 digests, `3600s` TTL, max `16` sessions, `HttpOnly`, `SameSite=Strict`, `Path=/api/v1`, `Secure=cfg.cookie_secure` (default `False` for loopback HTTP). Conflicting header + cookie credentials rejected (`401`). `GET /api/v1/auth/session` returns CSRF token only to already-authenticated callers (`no-store`).
- **Host, Origin, CORS & Body Limits (`middleware.py`):** `LocalSecurityMiddleware` enforces single `Host` matching `trusted_hosts` + bound port (`403`), single normalized `Origin` matching `trusted_origins` / `http://{host}:{port}` (`403`), rejects `Sec-Fetch-Site: cross-site` (`403`), disables CORS credentials (`access-control-allow-credentials: false`), and enforces `max_request_body_bytes` (`413`).
- **CSRF & Input Validation:** All state-changing endpoints (`import`, `runs`, `repair-proposals`, `decision`, `repaired runs`, `verify`, `promote`, `rollback`, `logout`) require `require_authenticated_csrf`. Strict Pydantic `extra="forbid", strict=True` and sanitized `ErrorResponse` (`errors.py`) enforced.

## 3. Recorder Privacy, Workflow Import, Execution & Reservation Security
- **Recorder Privacy (`extension/manifest.json`, `background.js`, `content.js`):** Restricted to `http://127.0.0.1:8765/reports*`, `all_frames: false`, `permissions: ["storage", "tabs"]`. Captures only the 4-event contract (`navigate`, `change` on `#report-period`/`#report-type`, `click` on `#export-csv`/`#download-report`); no passwords, cookies, or unrelated browsing data.
- **Workflow Import (`schemas.py`, `generator.py`):** Rejects duplicate JSON keys, enforces closed 4-event W-01 V1 mapping, computes canonical SHA-256, and never executes browser actions on import.
- **Deterministic Execution & Reservations (`executor.py`, `orchestrator.py`, `store.py`):** Closed action allowlist (`navigate`, `select_option`, `download`), `RuntimePolicy` origin/path/network interception, no AI-generated code. Reservations enforce single active execution (`ExecutionBusyError` `409`), and reservations alone cannot authorize repaired/promoted execution.

## 4. Approval, Option B, Repair Discovery, Verification, Promotion & Artifacts
- **Approval (`approval.py`, `repair_service.py`, `store.py`):** Single-use nonces stored as SHA-256 digests, `ApprovalVault` held in-memory (fails closed on restart), `DENY` cannot authorize execution, consumed/expired/mismatched credentials fail closed.
- **Option B (`authorization.py`):** Atomically binds execution to active `PROMOTED` revision (`version > 1`), parent provenance, exact workflow hash, proposal, historical consumed approval, verified run, current `policy_hash`, unchanged `outcome_spec`, and current reservation.
- **Repair Discovery (`repair.py`, `repair_service.py`):** Bounded to W-01 V1-to-V2 (`MAX_CANDIDATES=10`, `MIN_SCORE=80`, `MIN_SEPARATION=15`, `V2->V3` unsupported). **Residual finding (`REP-R01`, P2):** `discover_v2_candidates` runs `sync_playwright()` on the FastAPI request thread outside the 1-slot `ExecutionWorker` subprocess, creating minor local concurrency/latency exposure under concurrent repair requests.
- **Verification, Promotion & Rollback (`verifier.py`, `revision_service.py`):** Requires `ACTIONS_COMPLETED` + trusted run provenance + independent CSV checks; historical verification cannot be reused. `REV-MNT-01` fix in `revision_service.py` confirmed safe (removed unreachable duplicate check only; mandatory `expected_active_revision_id` CAS rollback preserved).
- **Artifact Retrieval & `NTV-064` (`artifact_service.py`, `api-client.ts`):** Pre-open `_validate_component_chain` + single-handle `os.fstat` + `S_ISREG` + exact size + SHA-256; frontend `requestBinary` enforces `MAX_ARTIFACT_BYTES` (`1 MiB`) streaming cap (`ART-R03`). **Preserved limitations:** `ART-R01` (Windows pre-open to `os.open` TOCTOU window), `ART-R04` (`os.O_NOFOLLOW` absent on Windows Python 3.14.7), and `NTV-064` (`2` symlink tests skipped with `WinError 1314`).
- **Audit & Redaction (`revision_management_service.py`):** Recursive `_sanitize_value` redacts `REDACTED_DETAIL_KEYS` in `detail_json`; append-only SQLite audit log (not claimed cryptographically tamper-proof).

## 5. Reliability, Recovery & Dependency Findings
- **`EXE-R01` (Partial):** `_WindowsJobObject` (`KILL_ON_JOB_CLOSE` + `TerminateJobObject`) + `taskkill /F /T` fallback verified for `worker_runner` + spawned Python child (`test_reliability_acceptance.py`), but direct Chromium descendant PID enumeration under timeout remains unasserted.
- **`EXE-R02` (Partial):** `recover_interrupted_jobs_and_reservations` marks interrupted jobs `OUTCOME_UNKNOWN` (`INTERRUPTED_AT_STARTUP`) and preserves `ORPHANED_LOCKED` if `is_process_alive(worker_pid)` is true; `ExecutionReservationModel` lacks process start-time metadata, mitigated conservatively by `ORPHANED_LOCKED`.
- **`REV-REL-01` (P1 — Investigated):** Concurrent `pytest` + `vitest` execution in `REV-002` produced `OUTCOME_UNKNOWN` (`EXECUTION_TIMEOUT` at 30s) in `test_api_revision_management.py` and a `findByRole` timeout in `repairs.test.tsx`; sequential execution passed cleanly (`2 passed in 88.86s`, `30 passed in 118.87s`). Crucially, the runtime failed safely (`OUTCOME_UNKNOWN` + clean termination + zero retry). Root cause is suspected CPU/resource contention under concurrent browser/JSDOM suites, not proven exclusively.
- **`REP-UI-R01` (Partial):** Mocked UI rejection coverage passes (`repairs.test.tsx`); live browser UI recovery after backend restart remains unautomated.
- **Operational & Dependency Security:** `scripts/start-local.ps1` / `stop-local.ps1` preserve `OPS-R01` (`start_time_utc` + `executable` + `-RuntimeDir` isolation); `UI-R02` production serving topology remains pending Phase 007. `REV-DEP-01` (P1 release blocker: `sqlalchemy` missing from `requirements.txt`, `playwright` only in `requirements-dev.txt`) remains deferred to `REV-005`. Network vulnerability scanning (`pip-audit`/`npm audit`) was `NOT RUN`.

## 6. Actual Targeted Validation (Sequential)
- `.\.venv\Scripts\python.exe -m pip check`: `No broken requirements found.` (exit `0`)
- `.\.venv\Scripts\python.exe -m pytest tests --collect-only -q`: `234 tests collected in 1.14s` (exit `0`)
- Targeted security & reliability suite (`test_api_security.py`, `test_security_test003.py`, `test_artifact_security.py`, `test_safety_matrix.py`, `test_authorization.py`, `test_authorization_security.py`, `test_approval.py`, `test_durable_approval.py`, `test_execution_worker.py`, `test_reliability_acceptance.py`, `test_runtime_independence.py`, `test_network_isolation.py`, `test_database_migration.py`): **`57 passed, 2 skipped in 66.74s (0:01:06)`** (exit `0`; skips: `test_artifact_security.py:151` & `test_safety_matrix.py:135` for `NTV-064` `WinError 1314`).

## 7. Mandatory `REV-005` Backlog & Preserved Governance Blockers
- **Mandatory `REV-005` Actions:** (1) Resolve `REV-DEP-01` (pin `sqlalchemy` and `playwright` in `requirements.txt` + clean-install check); (2) Run full sequential Python, Node, and Frontend regressions on final `REV-005` source.
- **Preserved Governance Blockers:** `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`.
- **Next:** Ready for **`REV-004` (Requirements Traceability, Acceptance and Competition Evidence Audit)**.
