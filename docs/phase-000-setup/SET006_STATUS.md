# SET-006 Status

- Status: In progress; environment partially inspected
- Date: 2026-12-03
- Evidence: EVD-000-006
- Production functionality: none implemented
- Installation/system changes: none

## Current result

Node.js, npm/npx, Git, Python/pip, Chrome, Docker CLI/Compose, and a Codex CLI binary were observed. Node, SQLite, Python 3.14.7 venv creation, and `pip check` in an empty venv passed. Python 3.14 is outside the provisional 3.13 recommendation and no Python 3.13 launcher runtime was found. Required dependency imports are absent. Docker Engine is unreachable. WSL/CIM access was denied. Antigravity UI integration, Codex permissions/model/effort, Playwright and extension readiness remain unverified or not run. Details are in the environment setup and smoke-test records.

Follow-up checks confirmed Docker Compose 5.7.0, Docker Engine unavailable (`docker version` exit 1), and no Python 3.13 launcher runtime (`py` launcher exit 103). The verification script now exits non-zero for mandatory missing, version-review, or configuration-required states; its latest execution exited 1.

SET-006 cannot be marked complete. Continue after resolving restricted checks and obtaining approval for any required installs/downloads/system changes. Handbook V3.0 remains unavailable, so target versions are provisional.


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

## DEP-004 refresh — 2026-12-13

Current checks confirm Node 24.21.0/npm 11.19.0 and Python 3.14.7/pip 26.2.1 are available; Node assertion, in-memory SQLite, global `pip check`, and temporary Python 3.14.7 venv creation passed. A Gate B-authorized metadata-only pip dry-run resolved FastAPI 0.168.0, Uvicorn 0.56.0, Pydantic 2.14.4, SQLAlchemy 2.1.10, pytest 9.2.0, Playwright 1.66.0, HTTPX 0.29.0 and dependencies on Python 3.14.7 without installing them. These versions are provisional and unapproved.

The Playwright smoke script stopped at the missing import; Chromium launch/DOM, API/ORM/Pytest, frontend/Vitest, extension loading, and container execution remain NOT_RUN. Docker Engine is unreachable; WSL status/list and CIM access remain denied. Antigravity workspace and Codex panel were visible, but Codex operation/settings remain unverified. PowerShell script execution remains blocked; no policy was changed.

**SET-006 / DEP-004 status remains IN_PROGRESS; BLK-04 remains OPEN.** No package, browser binary, Docker image, or system setting was installed/changed. See [current validation report](VALIDATION_REPORT.md), [tool version register](TOOL_VERSION_REGISTER.md), and [smoke results](SMOKE_TESTS.md). Phase 000/001 status is unchanged.

## Owner decision continuation — 2026-12-14

The owner selected Python 3.14.7 as the candidate development target, subject to final compatibility validation. This does not authorize creating a persistent environment or installing packages/browser binaries. The recorded disposable-environment packages, tests, and Chromium/DOM smoke are preserved in [SMOKE_TESTS.md](SMOKE_TESTS.md); the temporary venv was removed. Python 3.14.7 is present globally, but the imports are absent from the currently inspected global interpreter. Prepare a version-pinned persistent environment proposal and request separate exact installation approval. DEP-004 remains IN_PROGRESS and BLK-04 remains OPEN.

### DEP-004 Gate B follow-up — 2026-12-13

Owner-approved candidate packages were installed only in a disposable venv, and approved Playwright Chromium was downloaded to the user's local cache. `pip check`, imports, a minimal FastAPI/Pydantic/SQLAlchemy check, one Pytest test, and the local Playwright DOM smoke passed. The venv was removed; the browser cache remains. A Starlette TestClient deprecation warning recommends `httpx2`. These bounded smoke checks do not clear environment-wide gates or validate an application. Docker Engine, WSL/CIM access, Python 3.13, PowerShell policy, browser extension readiness, hardware details, and unavailable Handbook V3.0 remain outstanding. SET-006 / DEP-004 remain IN_PROGRESS, BLK-04 remains OPEN; no handover or phase advancement is authorized by these results.
