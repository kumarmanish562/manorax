# BUILD-007 Implementation Evidence — Option B Scoped Promoted-Revision Execution Authorization

- **Task:** `BUILD-007` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `11051c2`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*

## Previous Review Resolutions (`VER-R01`, `ART-R01`, `ART-R02`, `AUD-R01`, `AUTH-R01`)
- `VER-R01`: Historical verification remains immutable per `run_id`; `AuthorizationService` validates the full live promotion/verification/approval chain at issue and consume time.
- `ART-R01` / `ART-R02`: Preserved `NTV-064` Windows symlink limitation; no unverified Windows kernel race claims.
- `AUD-R01`: Updated `_sanitize_audit_detail` to recursively redact nested dicts and lists.
- `AUTH-R01`: Preserved `APPROVAL_REQUIRED` default fail-closed enforcement in `execute_workflow`.

## Files Created / Modified
- `manorax/authorization_schemas.py` (`AuthorizationMode`, `PromotedExecutionAuthContext`)
- `manorax/authorization.py` (`AuthorizationService`, `PromotedAuthorizationError`)
- `manorax/executor.py` (modified: `COR-003-03` executor-level Option B atomic claim & validation before Playwright launch)
- `manorax/revision_service.py` (modified: active-reservation conflict lock on promotion and rollback)
- `manorax/api/services/execution_worker.py` (modified: `promoted_auth_json` via stdin)
- `manorax/api/services/worker_runner.py` (modified: passes `promoted_auth` and `auth_store` to `execute_workflow`)
- `manorax/api/services/orchestrator.py` (modified: Option B issuance for active `PROMOTED` revisions)
- `manorax/api/services/revision_management_service.py` (modified: recursive `AUD-R01` redaction)
- `tests/test_api_revision_management.py` (modified: updated promoted execution expectation for Option B)
- `tests/test_authorization.py`, `tests/test_promoted_revision_authorization.py`, `tests/test_authorization_security.py`, `tests/test_api_promoted_execution.py`
- `evidence/004-build/BUILD-007.md`

## Architecture & `COR-003-03` / `COR-003-05` Assessment
- **Database Schema (`COR-003-05`):** Reused existing schema `0.2.0` (`execution_reservations.auth_mode='PROMOTED_OPTION_B'`, `auth_token_digest`, `consumed`) with zero migration needed.
- **Executor Enforcement (`COR-003-03`):** `execute_workflow` requires either `SINGLE_USE_APPROVAL` or `PROMOTED_OPTION_B` (`PromotedExecutionAuthContext` + `ManoraxStore`) for any `version > 1` or non-`#export-csv` workflow, atomically claiming `consumed=0 -> 1` in `BEGIN IMMEDIATE` before Playwright launch. Direct calls with fabricated contexts or standalone reservations fail closed (`BLOCKED` / `APPROVAL_REQUIRED`).
