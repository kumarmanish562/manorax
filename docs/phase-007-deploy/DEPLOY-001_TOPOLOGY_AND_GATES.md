# DEPLOY-001 — Same-Origin Production Topology & Safety Gate Contracts

- **Task:** `DEPLOY-001` (Phase 007 — Deploy)
- **Date:** 2026-12-27
- **Branch / HEAD:** `feat/manorax-deployment` at `625b359` (`625b3592a6656cc8dfb1d04fe2727fffd5c571ad`)
- **Database Schema:** `0.2.0` (preserved; no schema migration)
- **Scope:** Windows-first local-only runnable release (`127.0.0.1`). No public API exposure.

## 1. Same-Origin Production Topology (`DG-04`, `DG-05`, `UI-R02`)
- **Serving Model:** Local FastAPI (`127.0.0.1:8000`, configurable loopback port via `AppConfig`) serves both `/api/v1/*` and the compiled Vite SPA bundle (`frontend/dist`) on the same origin (`http://127.0.0.1:8000` / `http://localhost:8000`), removing the Vite dev server (`5173`) from production runtime.
- **Configuration (`manorax/api/config.py`):** Add an optional `frontend_dist_dir: Path | None` (with `..` traversal validation) defaulting to `None` in unit tests unless configured or enabled for production serving, preserving existing API-only unit tests.
- **Routing & API Isolation (`manorax/api/app.py`):**
  - All `/api/v1/*` routers remain registered first.
  - A catch-all `GET` / `HEAD` static + SPA fallback handler is mounted **after** API routers and **must reject** any path starting with `/api/` (returning sanitized `404` JSON via `StarletteHTTPException`, never `index.html`).
  - Static asset requests (e.g., `/assets/*`) resolve strictly within resolved `frontend_dist_dir` (rejecting `..`, symlinks/reparse points, or directory escapes) and return `404` if missing.
  - Non-asset SPA routes (e.g., `/`, `/login`, `/workflows`, `/workflows/:id`, `/runs/:id`, `/repairs/:id`, `/verification`, `/audit`, `/settings`) serve `frontend/dist/index.html` with `Cache-Control: no-store`, `Pragma: no-cache`, and `X-Content-Type-Options: nosniff`.
- **Security Middleware & Auth Preservation:**
  - `LocalSecurityMiddleware` continues enforcing single loopback `Host`, `Origin`, `Sec-Fetch-Site != cross-site`, `access-control-allow-credentials: false`, and `max_request_body_bytes`.
  - `POST /api/v1/auth/bootstrap`, `HttpOnly` `SameSite=Strict` `manorax_session` cookie (`path=/api/v1`), and `X-CSRF-Token` work identically on `http://127.0.0.1:8000` because `DEFAULT_TRUSTED_ORIGINS` already includes `http://127.0.0.1:8000` and `http://localhost:8000`.

## 2. Exclusive Runtime Database Ownership (`DG-06`, `EXE-R02`)
- **Problem:** `scripts/start-local.ps1` checks PID/ports, but direct `uvicorn manorax.api.app:create_app` against the same SQLite `db_path` is not blocked and could run `recover_interrupted_jobs_and_reservations` while another backend instance owns active jobs/reservations.
- **Contract (`DEPLOY-002`):**
  - In `create_app` lifespan, when `cfg.db_path != ":memory:"`, acquire a non-blocking OS-level exclusive lock on a sibling lockfile (`<db_path>.lock`, e.g., `msvcrt.locking(..., msvcrt.LK_NBLCK, 1)` on Windows; `fcntl.flock(..., LOCK_EX | LOCK_NB)` on POSIX) **before** `init_database(engine)` and `store.recover_interrupted_jobs_and_reservations(...)`.
  - Hold the lockfile handle open for the entire application lifespan and release/close it in `finally:` **after** `worker.shutdown()` and `engine.dispose()`.
  - If lock acquisition fails (`OSError`), fail fast immediately during startup without opening SQLite or modifying any `ApplicationJobModel` / `ExecutionReservationModel` rows.
  - `:memory:` and distinct `tmp_path` test DBs remain unaffected.

## 3. Preserved Gate Boundaries & Open Limitations
- **`EXE-R02`:** Conservative `ORPHANED_LOCKED` retention on startup recovery when `worker_pid` is alive remains preserved.
- **`ART-R01` / `ART-R04` / `NTV-064` (`DG-08`):** Windows Python 3.14.7 lacks `os.O_NOFOLLOW`; pre-open `_validate_component_chain` + single-handle `os.fstat` + `S_ISREG` + exact size + SHA-256 remain enforced, and `NTV-064` (`WinError 1314`) remains preserved.
- **Preserved Findings & Blockers:** `REP-R01`, `REP-UI-R01`, `REV-REL-01`, `EVD-R01`, `P0-03`/`D-UC-008` step-edit scope conflict, and formal governance blockers (`BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, `DEP-010`) remain open.
