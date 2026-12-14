# SET-006 Smoke Test Results

Only commands actually run are reported as results. The Gate A snapshot below predates the later owner-approved Gate B dependency install and Playwright Chromium download; Docker images were not downloaded.

| Test | Result | Evidence / limitation |
| --- | --- | --- |
| ENV-T01 Node runtime | PASS | `node --version` → v24.21.0; `node -e "console.log('node-smoke', 2+2)"` printed `node-smoke 4`. |
| ENV-T02 Python venv creation | PASS (Python 3.14.7 only) | `python -m venv <unique temp path>` exited 0; venv interpreter reported Python 3.14.7 and exited 0; temp environment removed. Does not verify requested 3.13 runtime. |
| ENV-T03 SQLite in-memory query | PASS | Python `sqlite3` in-memory `select 6*7` returned 42; SQLite 3.50.4. |
| ENV-T04 FastAPI/SQLAlchemy/Pydantic/Pytest/Playwright imports | FAIL / dependencies absent | `find_spec` returned false for all five packages. No installation attempted. |
| ENV-T05 pip check | PASS (empty isolated venv) | Fresh temporary venv: `No broken requirements found`, exit 0; temp environment removed. Does not validate application dependencies. |
| ENV-T06 Playwright Chromium launch | BLOCKED | Playwright package and browser binary absent; downloading requires approval. |
| ENV-T07 Playwright DOM interaction | BLOCKED | Depends on Playwright and browser; not run. |
| ENV-T08 Docker hello-world | BLOCKED / NOT_RUN | Docker Engine is unreachable at the default named pipe; pulling an image would require approval. |
| ENV-T09 Codex environment inspection | PARTIAL | CLI version resolved; model, effort, sandbox, approvals, auth readiness not exposed. No Codex subtask execution attempted. |
| ENV-T10 Chrome extension readiness | PARTIAL / NOT_VERIFIED | Chrome executable found; extension developer mode and Antigravity project setup not inspected. |

Python dependency import observation command: `python -c "import importlib.util as u; print({n: bool(u.find_spec(n)) for n in ['fastapi','sqlalchemy','pydantic','pytest','playwright']})"`.

`scripts/smoke_playwright.py` is prepared but NOT_RUN because Playwright and Chromium are not installed; obtaining them requires approval.

## DEP-004 Gate A refresh — 2026-12-13

| Test | Result | Evidence / limitation |
|---|---|---|
| ENV-T01 Node runtime | PASS | Node v24.21.0; assertion printed `NODE_OK 42`, exit 0. |
| ENV-T02 Python venv | PASS | Owner-approved temporary venv created with Python 3.14.7, exit 0; used for resolver dry-run. |
| ENV-T03 SQLite | PASS | Python in-memory query `select 6*7` returned 42; SQLite 3.50.4, exit 0. |
| ENV-T04 application dependency imports | BLOCKED / NOT INSTALLED | Active global Python lacks FastAPI, Pydantic, SQLAlchemy, pytest, Playwright, and HTTPX. Resolver dry-run does not install packages. |
| ENV-T05 pip check | PASS, limited | `python -m pip check` reported no broken requirements, exit 0, in active global environment. This is not project dependency validation. |
| DEP-004 resolver dry-run | PASS, metadata only | Temporary Python 3.14.7 venv; `pip install --dry-run --report ... fastapi uvicorn pydantic sqlalchemy pytest playwright httpx` resolved dependencies, exit 0. No packages installed; versions remain unapproved and unpinned. |
| ENV-T06 Playwright browser launch | NOT RUN | Playwright not installed; browser binaries were not downloaded. |
| ENV-T07 Playwright DOM interaction | BLOCKED / NOT RUN | Existing script exited 1 at import with `ModuleNotFoundError: No module named 'playwright'`; launch was not reached. |
| ENV-T08 Docker container | NOT RUN | Engine unavailable at default named pipe; no image pulled or container run. |
| ENV-T09 Codex | PARTIAL | CLI version works and Antigravity Codex panel rendered; actual Codex operation/settings not verified. |
| ENV-T10 Chrome extension | NOT VERIFIED | Chrome executable found; Developer Mode and unpacked extension not inspected/loaded. |
| ENV-T11–T14 API/Pydantic/SQLAlchemy/Pytest | NOT RUN | Packages only resolved as metadata; no installation or functional tests. |
| ENV-T15–T19 TypeScript/Vite/Vitest | NOT RUN | No frontend directory or package manifest; tools not found as commands. |

`& .\\scripts\\verify-environment.ps1` was blocked by PowerShell execution policy. Policy was not bypassed or changed. Initial pip dry-run failed with `WinError 10013` network denial; after owner-authorized network escalation, the same dry-run completed successfully. No browser download, Docker execution, or system change occurred.

## DEP-004 Gate B — approved isolated smoke checks — 2026-12-13

| Test | Result | Evidence / limitation |
|---|---|---|
| Candidate package installation | PASS | All 26 resolver candidates installed in a disposable Python 3.14.7 venv; no global or repository installation. |
| `pip check` | PASS | `No broken requirements found`. |
| Imports | PASS | FastAPI 0.168.0, Uvicorn 0.56.0, Pydantic 2.14.4, SQLAlchemy 2.1.10, Pytest 9.2.0, Playwright 1.66.0, HTTPX 0.29.0 imported. |
| API/Pydantic/ORM | PASS | FastAPI TestClient posted a Pydantic model and in-memory SQLAlchemy SQLite returned 42; printed `API_ORM_OK`. Starlette emitted a TestClient/HTTPX deprecation warning recommending `httpx2`. |
| Pytest | PASS | One isolated temporary test passed (`1 passed in 0.16s`). |
| Playwright Chromium / DOM | PASS | Approved Playwright Chromium 160.0.8195.19 (headless shell included) downloaded; existing local-only script printed `PLAYWRIGHT_OK`. No personal browser profile or external site used. |

The disposable venv and test file were removed after execution. Playwright-managed Chromium remains in the user's local cache. These are smoke checks on Python 3.14.7, not a full application or production compatibility assessment. Docker, WSL, extension loading, and frontend build checks remain blocked or not run as described above.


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
