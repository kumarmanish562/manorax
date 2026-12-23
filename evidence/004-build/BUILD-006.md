# BUILD-006 Implementation Evidence — Independent Verification, Promotion, Rollback, Audit & Secure Artifacts

- **Task:** `BUILD-006` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `f6b40e9`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Previous Review Resolutions (`REP-R01`–`REP-R05`)
- `REP-R01`: Confirmed `discover_v2_candidates` enforces exact origin/route, aborts external routes, disables downloads, caps candidates at 10, and closes browser resources in `finally:`.
- `REP-R02`: Confirmed `ApprovalVault` fails closed after restart without reconstructing nonces from SQLite digests.
- `REP-R03`–`REP-R05`: Verified repair security coverage, verification boundary, and `180s` subprocess timeout rationale (`test_runtime_independence.py`); `EXE-R01`/`EXE-R02` limitations preserved.

## Files Created / Modified
- `manorax/api/schemas/artifacts.py`, `manorax/api/services/artifact_service.py`, `manorax/api/routers/artifacts.py` (`COR-003-04`)
- `manorax/api/schemas/verification.py`, `manorax/api/services/verification_service.py`, `manorax/api/routers/verification.py`
- `manorax/api/schemas/revisions.py`, `manorax/api/schemas/audit.py`, `manorax/api/services/revision_management_service.py`, `manorax/api/routers/revisions.py`, `manorax/api/routers/audit.py`
- `manorax/store.py` (modified: verification & paginated audit queries)
- `manorax/api/app.py` (modified: registered verification, revisions, audit, artifacts routers)
- `tests/test_api_health.py`, `tests/test_api_security.py` (updated unimplemented 404 route list)
- `tests/test_artifact_security.py`, `tests/test_api_artifacts.py`, `tests/test_api_verification.py`, `tests/test_api_revision_management.py`, `tests/test_api_audit.py`
- `evidence/004-build/BUILD-006.md`

## Controls & Boundaries
- `COR-003-04`: `read_validated_artifact_bytes` enforces trusted root containment, flat `.csv` filename, Windows reserved name & reparse-point checks, single-handle `os.open` + `os.fstat` (`S_ISREG`), bounded read (`<= 1 MiB`), and exact size + SHA-256 verification before returning those same in-memory bytes with `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`, and `Content-Disposition: attachment`.
- Preserves `APPROVAL_REQUIRED` after promotion (`BUILD-007` Option B remains unimplemented) and `NTV-064` Windows symlink limitation.
