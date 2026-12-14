# SET-006 Evidence Register — EVD-000-006

| Artifact | Purpose | State |
| --- | --- | --- |
| `ENVIRONMENT_VERIFICATION.md` | Summary and limitations | Recorded |
| `tool-versions.txt` | Observed tool/system versions | Recorded |
| `runtime-smoke-tests.txt` | Runtime/SQLite/dependency observations | Recorded |
| `playwright-verification.txt` | Playwright outcomes | Not run, accurately recorded |
| `docker-verification.txt` | Docker CLI/engine/container outcomes | Engine and container not verified/run |
| `scripts/smoke_playwright.py` | Reusable local DOM smoke test | Prepared; not run because Playwright/Chromium absent and download approval pending |
| `CODEX_SESSION_RECORD.md` | Codex/IDE evidence and unavailable settings | Recorded |
| `MODEL_SELECTION_RECORD.md` | Model/effort disclosure status | Not exposed |

No screenshots, downloaded installers, container logs, or Playwright logs were captured. See `docs/phase-000-setup/SET006_STATUS.md` for remaining work.

## Owner decision continuation — 2026-12-14

The owner selected Python 3.14.7 as a candidate, subject to compatibility validation. This does not authorize a persistent environment install. Preserve the existing disposable-environment and Chromium/DOM smoke results in `docs/phase-000-setup/SMOKE_TESTS.md`; no test was rerun for this decision record. See [owner decision confirmation](../OWNER_DECISION_CONFIRMATION_2026-12-14.md).

## DEP-004 Gate A evidence refresh — 2026-12-13

| Evidence | Actual result | Limits |
|---|---|---|
| Runtime/tool inventory | Current versions and command availability recorded in `docs/phase-000-setup/TOOL_VERSION_REGISTER.md`. | CIM denied; Windows edition and hardware details unknown. |
| Node and SQLite assertions | Both passed; Node v24.21.0; SQLite 3.50.4. | Runtime checks only; no app implementation. |
| Python dependency resolution | Owner-approved temporary Python 3.14.7 venv; metadata-only pip dry-run succeeded with exit 0 after sandbox network denial and authorized retry. Direct versions: FastAPI 0.168.0, Uvicorn 0.56.0, Pydantic 2.14.4, SQLAlchemy 2.1.10, pytest 9.2.0, Playwright 1.66.0, HTTPX 0.29.0. | No packages installed; no package imports, functional API/ORM tests, Pytest run, or browser launch. The task-created venv/report were removed after recording the output. |
| Playwright smoke script | Exited 1 at missing `playwright` import. | Browser launch was not reached; no browser binaries downloaded. |
| Docker/WSL | CLI/Compose versions read; Docker Engine connection failed; WSL status/list access denied. | No image pulled or container run. |
| Antigravity UI | MANORAX workspace with AGENTS.md and Codex side panel rendered. | No Codex action, credentials, account data, model, or effort inspected. |
| PowerShell verification script | Direct invocation blocked by execution policy. | No bypass or policy change. |

Commands, results, compatibility references, and unrun checks are recorded in `docs/phase-000-setup/VALIDATION_REPORT.md` and `SMOKE_TESTS.md`. No screenshots or private account details were stored. SET-006 remains IN_PROGRESS; DEP-004 and BLK-04 remain open.

## DEP-004 Gate B approved isolated checks — 2026-12-13

| Evidence | Actual result | Limits |
|---|---|---|
| Disposable package installation | All 26 dry-run candidates installed into temporary Python 3.14.7 venv; `pip check` passed. | No global/repository install; resolver versions are not approved production pins. Temporary venv removed. |
| Imports and API/ORM | Direct packages imported; FastAPI TestClient/Pydantic request and in-memory SQLAlchemy SQLite checks passed. | Minimal synthetic smoke only; no application code. Starlette emitted HTTPX deprecation warning recommending `httpx2`. |
| Pytest | One disposable arithmetic smoke test passed. | Not project tests; temporary test file removed. |
| Playwright | Chromium 160.0.8195.19 downloaded with approval; local-only DOM smoke printed `PLAYWRIGHT_OK`. | No external site/profile; browser cache remains in user's local cache. |

Detailed statuses are in `docs/phase-000-setup/SMOKE_TESTS.md` and `VALIDATION_REPORT.md`. No screenshot or browser profile data captured. SET-006 and DEP-004 remain IN_PROGRESS; BLK-04 remains open.


## SET-006 refresh ? 2026-12-04

Status: IN_PROGRESS; mandatory readiness criteria unmet. Actual commands, UTC timestamp, outputs and exit codes: `evidence/000-setup/SET-006/verification-refresh-2026-12-04.json`. Historical results remain historical.

| Tool / check | Fresh observation |
| --- | --- |
| Windows / hardware | 64-bit runtime 10.0.26300.0. CIM access denied; edition/support, CPU, RAM, virtualization NOT_VERIFIED. Disk query returned no usable capacity values. |
| Shell / WinGet | PowerShell 5.1.26100.9818. PowerShell 7 and WinGet not found on PATH; installation outside PATH not ruled out. |
| Git / Node / npm | 2.56.1.windows.2 / 24.21.0 / 11.19.0; match provisional major-version targets. |
| Python / pip | 3.14.7 / 26.2.1; VERSION_REVIEW_REQUIRED. Python 3.13 launcher lookup exit 103, not found. |
| Chrome | 158.0.8127.89 executable metadata; current stable/support and extension Developer Mode NOT_VERIFIED. |
| Docker / Compose | CLI 29.9.3 / Compose 5.7.0. Engine query BLOCKED. |
| WSL | Version reports 3.0.5.0; status access denied. WSL 2 backend readiness NOT_VERIFIED. |
| GitHub CLI | OPTIONAL; not found on PATH. |
| Codex / Antigravity | codex.cmd reports 0.174.0. Antigravity not found on PATH; installation and active IDE integration NOT_VERIFIED. |

| Smoke test | Actual result |
| --- | --- |
| ENV-T01 Node | PASS: asserted 42, printed NODE_OK 42, exit 0. |
| ENV-T02 venv | PASS on Python 3.14.7, exit 0; isolated temporary venv removed on completion. |
| ENV-T03 SQLite | PASS: in-memory query assertion 42, SQLite 3.50.4, exit 0. |
| ENV-T04 imports | FAIL: FastAPI, SQLAlchemy, Pydantic, Pytest and Playwright absent in fresh venv, exit 1. Other environments not exhaustively inspected. |
| ENV-T05 pip check | PASS in empty venv, exit 0; does not verify project dependency compatibility. |
| ENV-T06 browser install/launch | NOT_RUN: package/browser download approval pending. |
| ENV-T07 Playwright DOM | NOT_RUN: prerequisites absent. |
| ENV-T08 Docker hello-world | NOT_RUN: engine blocked and image/container approval pending. |
| ENV-T09 Codex | PARTIAL: CLI observed; IDE integration and auth NOT_VERIFIED. |
| ENV-T10 extension | NOT_VERIFIED: Developer Mode interface not inspected. |

Direct ps1 execution was policy-blocked although the wrapper returned 0; recorded as BLOCKED, not PASS. Initial script-block execution exposed a collection scope error. Fixed script-scoped result initialization, fail-fast internal errors, native-output handling, .cmd Codex resolution and overly broad compatibility labels. Final script-block invocation ran and exited 1, correctly reporting mandatory failures. No execution policy was changed.

Actual model: gpt-6.1-sol; effort NOT_EXPOSED. Existing model used for bounded inspection/troubleshooting; no model switch. Runtime exposes workspace-write for MANORAX, restricted network and automatic escalation review. Auth readiness and IDE configuration NOT_VERIFIED. No secret files or browser profiles inspected. Docker emitted config access warnings; config content was not read.

No software, packages, browser binaries or images installed/downloaded; no PATH, system, Git identity or repository configuration changed. The existing approval-dependent installation plan remains pending: PowerShell 7/WinGet, side-by-side Python 3.13, isolated smoke dependencies/browser, Docker/WSL configuration. Vendor versions/support not freshly verified. Handbook targets remain provisional; SET-002/003/004 remain open and SET-005 BLOCKED.

SET-007 handover: Git is available; identity/authentication/editor integration require separate verification. No commit or push performed; environment completion not established.
