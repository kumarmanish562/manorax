# BUILD-002 Implementation Evidence — Local API Security & Owner Session Authorization

- **Task:** `BUILD-002` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `3d283b4`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Files Created / Modified
- `manorax/api/security/__init__.py`
- `manorax/api/security/bootstrap.py`
- `manorax/api/security/sessions.py`
- `manorax/api/security/middleware.py`
- `manorax/api/security/dependencies.py`
- `manorax/api/routers/auth.py`
- `manorax/api/app.py` (modified)
- `manorax/api/config.py` (modified)
- `manorax/api/errors.py` (modified)
- `tests/test_api_security.py`
- `evidence/004-build/BUILD-002.md`

## Security Architecture Summary (`COR-003-01`)
- **Owner Bootstrap:** Lifespan generates a high-entropy `secrets.token_urlsafe(32)` code, retains only its SHA-256 digest in `BootstrapManager` (`ttl=120s`, `max_attempts=5`), and prints it once to `sys.stdout` (never to application logs, URLs, or audit). `POST /api/v1/auth/bootstrap` atomically verifies and consumes the credential under `threading.Lock`. Recovery on expiry/consumption/lockout is restarting the local server process.
- **Sessions & CSRF:** `SessionManager` stores only SHA-256 digests of opaque session tokens and session-bound CSRF tokens in memory (`ttl=3600s`, `max_sessions=16`), cleared on shutdown/restart. `POST /api/v1/auth/bootstrap` returns `{ session_token, csrf_token, expires_at }` and sets `HttpOnly; SameSite=Strict; Path=/api/v1` cookie `manorax_session` (`Secure=False` on local HTTP). `GET /api/v1/auth/session` requires session auth and omits raw tokens. `POST /api/v1/auth/logout` requires session auth + `X-CSRF-Token`, revokes the session, and clears the cookie.
- **Host / Origin / CORS / Body Limits:** `LocalSecurityMiddleware` enforces single strict `Host` matching `trusted_hosts` and bound port (ignoring `X-Forwarded-Host`), rejects `Origin: null`, `Sec-Fetch-Site: cross-site`, and untrusted origins, enforces restricted CORS (`allow_credentials=false`, no wildcards, `Vary: Origin`), and caps request body size at `256 KiB`.
- **Preserved Boundaries:** `APPROVAL_REQUIRED` enforcement, `BLK-02`, `BLK-03`, `BLK-05`, `BLK-07`, `BLK-08`, `DEP-002`, and `NTV-064` remain preserved; no Option B or schema `0.2.0` changes implemented.
