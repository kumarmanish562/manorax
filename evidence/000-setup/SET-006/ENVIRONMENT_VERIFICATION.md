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
