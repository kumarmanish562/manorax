# SET-006 Environment Verification — EVD-000-006

- Date: 2026-12-03 (client date)
- Phase/task: 000 / SET-006
- IDE requested: Antigravity (UI not inspected)
- Agent: Codex CLI binary available in Antigravity extension path; UI integration not verified
- Model identifier: NOT_EXPOSED
- Reasoning effort: NOT_EXPOSED
- Commit: none

## Summary

Read-only inspection confirmed Windows 64-bit runtime, Node 24.21.0, npm 11.19.0, Git 2.56.1, Python 3.14.7, pip 26.2.1, Chrome 158.0.8127.89, Docker CLI 29.9.3, and Codex CLI 0.171.0-alpha.13.2. Node and SQLite smoke checks passed. Python dependency imports failed because the requested packages are absent. System inventory/WSL checks were denied; Docker engine and actual Antigravity integration remain unverified.

No software, browser binaries, packages, or images were installed. No PATH or system settings were modified. Full status is in `docs/phase-000-setup/TOOL_VERSION_REGISTER.md` and `SMOKE_TESTS.md`.

## Actual command outcomes

- `node --version`: v24.21.0.
- `node -e "console.log('node-smoke', 2+2)"`: printed `node-smoke 4`.
- `npm.cmd --version`: 11.19.0.
- `npx.cmd --version`: 11.19.0; exit 0.
- `python --version`: Python 3.14.7.
- `python -m pip --version`: pip 26.2.1.
- Python SQLite in-memory query: SQLite 3.50.4; `select 6*7` returned 42.
- Python 3.14.7 isolated venv creation and interpreter invocation: exit 0; temporary directory removed.
- `pip check` in a fresh empty temporary venv: `No broken requirements found`, exit 0; does not validate project dependencies.
- Dependency `find_spec`: FastAPI, SQLAlchemy, Pydantic, Pytest, Playwright all absent.
- `git --version`: 2.56.1.windows.2.
- `docker --version`: 29.9.3; CLI warned that Docker user config was inaccessible. No config contents were read.
- `wsl --status`: access denied (`Wsl/E_ACCESSDENIED`).
- `wsl --list --verbose`: access denied (`Wsl/E_ACCESSDENIED`).
- `py -3.13 --version` and `py -3.13 -m pip --version`: no suitable runtime; each exit 103.
- `docker compose version`: Docker Compose v5.7.0; exit 0.
- `docker version`: Docker CLI 29.9.3 available, but daemon pipe connection failed; exit 1.
- CIM OS/CPU/RAM queries: access denied.
- Verification script: see `runtime-smoke-tests.txt`; result and exit status recorded there.

The reusable script was executed with Windows PowerShell 5.1 using `-NoProfile -ExecutionPolicy Bypass` for that process only; no machine or user policy was changed. After correcting its mandatory-failure behavior, it exited 1 due to mandatory Windows version review, missing PowerShell 7 and WinGet, Python version review, and Docker Engine configuration required. This is a failed readiness check, not an installation attempt.

Raw tool-version and smoke-test artifacts are limited to actual observations; no screenshots or external install logs were created.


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
