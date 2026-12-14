# SET-006 Tool Version Register

Observed during read-only inspection on 2026-12-03 (client date). Targets are provisional per supplied SET-006 plan, pending Handbook V3.0.

| Tool | Observed | Classification | Notes |
| --- | --- | --- | --- |
| Windows | `10.0.26300.0`, 64-bit | VERSION_REVIEW | Windows API release caption/CIM query denied; exact supported Windows 11 channel not confirmed. |
| PowerShell | 5.1.26100.9818 | VERSION_REVIEW | Session shell; PowerShell 7 target not found. |
| WinGet | Not found on PATH | MISSING | Installation state outside PATH not checked. |
| Git | 2.56.1.windows.2 | PASS | Meets proposed Git 2.x line. |
| Antigravity | Not independently verified | NOT_VERIFIED | IDE UI/process inventory did not expose a running process; do not infer absent. |
| Codex | `codex-cli 0.171.0-alpha.13.2` | VERSION_REVIEW | Binary resolved inside Antigravity extension directory; CLI warned about home/PATH aliases. Existing UI integration not verified. |
| Node.js | v24.21.0 | PASS | Runtime smoke expression passed. |
| npm | 11.19.0 via `npm.cmd` | PASS | `npm.ps1` invocation is blocked by PowerShell execution policy; `.cmd` works. |
| npx | 11.19.0 via `npx.cmd` | PASS | Command exited 0. |
| Python | 3.14.7 | VERSION_REVIEW | Newer than provisional 3.13.x target; compatibility with eventual handbook requirements unknown. |
| pip | 26.2.1 via `python -m pip` | PASS | Direct `pip.exe` blocked by application control; module invocation works. |
| Chrome | 158.0.8127.89 | PASS | Found at `C:\Program Files\Google\Chrome\Application\chrome.exe`. |
| Docker CLI | 29.9.3 | PASS | CLI version verified. Docker user configuration access warning encountered; contents were not opened. |
| Docker Compose | v5.7.0 | PASS | `docker compose version` exited 0. |
| Docker Engine | Unavailable at default named pipe | CONFIGURATION_REQUIRED | `docker version` exited 1; client works but cannot connect to `//./pipe/docker_engine`. |
| Python 3.13 launcher target | No suitable Python runtime found | MISSING | `py -3.13 --version` and `py -3.13 -m pip --version` each exited 103. Python 3.14.7 remains installed. |
| WSL | WSL reports version 3.0.5.0 | BLOCKED | `wsl --status` and `wsl --list --verbose` denied; WSL 2 distro/state not confirmed. |
| GitHub CLI | Not found on PATH | OPTIONAL | Not required by supplied plan. |

### System resources and environment

- Architecture: 64-bit Windows OS confirmed using .NET runtime API.
- CPU, RAM, virtualization, and disk free space: NOT_VERIFIED; CIM queries were denied and `Get-PSDrive` exposed no capacity figures in this session.
- PATH: command resolution was used for listed tools; PATH contents were not dumped to avoid unnecessary environment exposure.
- Codex model, reasoning effort, sandbox and approval settings: NOT_EXPOSED by shell/session metadata.

## DEP-004 Gate A refresh — 2026-12-13

Fresh observations supplement the 2026-12-04 snapshot; historical entries are retained.

| Tool / environment | Current observation | Classification / limitation |
|---|---|---|
| Windows | 64-bit; runtime API `10.0.26300.0`; WSL output included build `10.0.26300.10251` | Microsoft maps build 26300 to Windows 11 26H2. CIM denied; exact edition and hardware resources remain NOT_VERIFIED. |
| PowerShell / WinGet | PowerShell 5.1.26100.10248; PowerShell 7 and WinGet not found on PATH | Existing verification script blocked by execution policy; policy was not changed. |
| Git | 2.56.1.windows.2 | Version command succeeded. |
| Node / npm / npx | v24.21.0 / 11.19.0 / 11.19.0 | Version commands succeeded; Node assertion passed. Vite compatibility is runtime-level only; no frontend project/build exists. |
| Python / pip | 3.14.7 / 26.2.1 | Python 3.13 launcher lookup exit 103. Python 3.14 is a candidate after successful package metadata resolution; no project runtime baseline approved. |
| Chrome | 158.0.8127.108 | Executable metadata read; Developer Mode and extension loading not checked. |
| Docker CLI / Compose | 29.9.3 / 5.7.0 | Version commands succeeded. |
| Docker Engine | Could not connect to `//./pipe/docker_engine` | `docker version` exit 1; no container run. |
| WSL | WSL 3.0.5.0 reported | `wsl --status` and `wsl --list --verbose` returned access denied; distribution/backend readiness unknown. |
| GitHub CLI | 2.106.1 | Available; optional. |
| Codex CLI | 0.174.0 | Version command exit 0; CLI warned it could not create PATH aliases because the home directory was not found. |
| Antigravity / Codex UI | MANORAX workspace opened; AGENTS.md visible; Codex side panel rendered | UI presence only. Codex operation, authentication, model selection, terminal permissions, and sandbox configuration were not tested. |

### Python dependency metadata resolution

With owner Gate B approval, a temporary Python 3.14.7 venv was created and `pip install --dry-run --report ... fastapi uvicorn pydantic sqlalchemy pytest playwright httpx` completed with exit 0 after the sandbox blocked the first network attempt. PyPI resolved these requested direct packages:

`fastapi==0.168.0`, `uvicorn==0.56.0`, `pydantic==2.14.4`, `SQLAlchemy==2.1.10`, `pytest==9.2.0`, `playwright==1.66.0`, `httpx==0.29.0`.

Transitive dependency metadata resolved without a reported conflict. The command used `--dry-run`; packages were not installed and application imports or functional compatibility were not tested. These are observed resolver results, not approved production pins. The temporary venv and report were removed after recording the result; no project files or global packages were changed.

### DEP-004 Gate B isolated verification — 2026-12-13

Owner-approved exact candidate set was installed into a disposable Python 3.14.7 venv, with Playwright-managed Chromium downloaded to the local Playwright cache. `pip check` passed. Imports passed for all seven direct packages. An in-memory FastAPI TestClient/Pydantic request and SQLAlchemy SQLite query passed (`API_ORM_OK`); one isolated Pytest test passed; `scripts/smoke_playwright.py` passed against its local inline HTML (`PLAYWRIGHT_OK`). Starlette emitted a deprecation warning that its TestClient use of HTTPX is deprecated and recommends `httpx2`; this is a compatibility warning requiring review. The temporary venv was removed after the checks. The Playwright browser cache remains locally installed. These are environment smoke results, not production pins or application acceptance.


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
