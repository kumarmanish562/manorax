# BUILD-003 Implementation Evidence — Workflow Import, List, Detail, and Revision APIs

- **Task:** `BUILD-003` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `48e23f4`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## BUILD-002 Security Review Resolutions
- **`SEC-R01` (Browser & CLI Transport):** Preserved `X-Manorax-Token` in-memory React client transport from `COR-003-01` and local CLI usage alongside `HttpOnly; SameSite=Strict; Path=/api/v1` cookie support for same-origin/proxied browser use.
- **`SEC-R02` (CORS & Cookie Integration):** Preserved `Access-Control-Allow-Credentials: false` with exact `trusted_origins` matching (Vite dev proxy / same-origin avoids cross-origin cookie transport).
- **`SEC-R03` (CSRF Recovery):** Added `csrf_token` to `GET /api/v1/auth/session` (`SessionStatusResponse`) with `Cache-Control: no-store`, enabling authenticated browser reload CSRF recovery without exposing the raw `session_token`.
- **`SEC-R04` (Bootstrap Secret Handling):** Verified terminal delivery writes only to `sys.stdout` (not Python `logging` or persistent evidence).
- **`SEC-R05` (Security Coverage):** Added focused negative tests in `tests/test_api_security.py` for CSRF recovery, header+cookie conflict rejection, and `413` oversized payload rejection.

## Files Created / Modified
- `manorax/api/schemas/__init__.py`
- `manorax/api/schemas/workflows.py`
- `manorax/api/services/__init__.py`
- `manorax/api/services/workflow_service.py`
- `manorax/api/routers/workflows.py`
- `manorax/store.py` (modified: read-only `list_workflows`, `get_workflow_record`, `list_revisions`, `get_revision_record`)
- `manorax/api/security/sessions.py` (modified: `SEC-R03`)
- `manorax/api/security/dependencies.py` (modified: `SEC-R03`)
- `manorax/api/routers/auth.py` (modified: `SEC-R03`)
- `manorax/api/app.py` (modified: register `workflows.router`)
- `tests/test_api_health.py` (modified: remove `/api/v1/workflows` from 404 list)
- `tests/test_api_security.py` (modified: `SEC-R03`/`SEC-R05` tests, remove `/api/v1/workflows` from 404 list)
- `tests/test_api_workflows.py`
- `evidence/004-build/BUILD-003.md`

## Implemented Endpoints & Persistence
- `POST /api/v1/workflows/import` (`require_authenticated_csrf`) — validates `RecorderSession` v0.1.0, invokes `generate_workflow(..., input_classification="recorder_export")`, persists via `ManoraxStore.save_initial_workflow` (`201` created / `200` identical idempotent / `409` conflict).
- `GET /api/v1/workflows` (`require_authenticated_session`, bounded `limit=1..100`, `offset=0..10000`).
- `GET /api/v1/workflows/{workflow_id}` (`require_authenticated_session`).
- `GET /api/v1/workflows/{workflow_id}/revisions` (`require_authenticated_session`, bounded pagination).
- `GET /api/v1/workflows/{workflow_id}/revisions/{revision_id}` (`require_authenticated_session`, enforces workflow ownership).
- SQLite schema version remains `0.1.0`; no execution, repair, promotion, or Option B routes added.
