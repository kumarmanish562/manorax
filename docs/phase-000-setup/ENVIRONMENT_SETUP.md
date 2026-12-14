# SET-006 Development Environment Setup

**Status:** Inspection in progress; Python 3.14.7 selected by owner as candidate target; no persistent environment or system configuration changed by this continuation.

## Provisional tool targets

The versions below come from the supplied SET-006 plan. The owner has confirmed Handbook V3.0 authority and selected Python 3.14.7 as a candidate; final compatibility validation remains required. Antigravity is the requested primary IDE; do not install VS Code or another IDE, and do not duplicate a functional Codex integration.

| Tool | Target / status |
| --- | --- |
| Windows | Supported Windows 11 release; exact release access check restricted |
| PowerShell | Stable 7.x; current session is Windows PowerShell 5.1 |
| WinGet | Current stable; command not found |
| Git | Current stable 2.x |
| Node.js / npm | Node 24.x LTS and compatible npm |
| Python / pip | Python 3.14.7 selected as candidate; compatibility validation pending |
| Chrome | Current stable |
| Docker / Compose | Current supported stable |
| WSL | WSL 2 |
| GitHub CLI | Optional |

See [TOOL_VERSION_REGISTER.md](TOOL_VERSION_REGISTER.md) for observed versions and classifications.

## Installation and configuration policy

This run was read-only. Before installing/updating software, changing PATH, enabling Windows features, or modifying system settings, request approval. Prefer vendor-published installation instructions. Do not change Git identity or create a GitHub repository in SET-006. Do not inspect personal browser data or secret-bearing configuration files.

## Pending installation/configuration plan

No commands below have been run as a persistent-environment installation. Handbook V3.0 is owner-confirmed; Python 3.14.7 is the candidate target. Prior disposable-environment smoke results are recorded in `SMOKE_TESTS.md`; those tested package versions are not an approved persistent dependency lock. WinGet is not currently available, therefore exact package metadata/version cannot yet be queried. If the owner approves the exact install batch, inspect each exact package/version before installation.

| Item | Current finding | Proposed source/action | Permission boundary |
| --- | --- | --- | --- |
| PowerShell 7 | PowerShell 5.1 present; `pwsh` absent | Official [PowerShell install guide](https://learn.microsoft.com/powershell/); after WinGet is available, inspect `Microsoft.PowerShell`, then `winget install --id Microsoft.PowerShell --exact`. | Owner approval before install; check elevation requirement shown by installer. |
| WinGet | Command absent | Microsoft Store → App Installer (official package); verify `winget --version` afterward. | Owner approval; Store/installer may require user confirmation. |
| Persistent Python environment | Python 3.14.7 candidate present; no persistent project venv | After a separate exact install approval, create a project-local venv with the selected interpreter and install only an approved, version-pinned dependency set. | Candidate decision recorded; exact persistent package/install approval still required; no global install or PATH change. |
| Docker Engine | Docker CLI/Compose installed; daemon named pipe unavailable | Open existing Docker Desktop through its UI, review its startup/WSL backend status, then rerun `docker version`. Do not reinstall. | Owner action/approval for GUI start or system/backend changes; WSL/CIM access is currently restricted. |
| Playwright smoke dependencies | Package imports absent | After approval, in an isolated temporary venv run `python -m pip install fastapi sqlalchemy pydantic pytest playwright`, `python -m pip check`, then `python -m playwright install chromium`; run `scripts/smoke_playwright.py`. | Separate approval for package and browser downloads. No global install. |
| Docker hello-world | Not run | After engine is verified and image pull approved: `docker run --rm hello-world`. | Approval required before image download/container execution. |
| Antigravity/Codex UI | Existing Codex CLI binary observed; IDE interface/settings not accessible to shell audit | Owner verifies installed Antigravity version, integration, model, effort, sandbox, approval policy, and workspace access in the UI. | No credential inspection; do not loosen security. |

Chrome, Git, Node.js/npm, Docker CLI and Compose were observed, so no reinstall is proposed. WSL, hardware/virtualization details, Chrome extension Developer Mode, and exact Windows release support remain owner/system verification items.

## Current blockers

Windows CIM inventory and WSL status commands returned access denied. Docker CLI emitted an access-denied warning when trying to read its user configuration; no configuration contents were viewed. Antigravity UI state and Codex sandbox/approval settings are not visible from this shell session. Python dependency and Playwright browser checks require additional packages/downloads and have not been run.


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

No software, packages, browser binaries or images were installed/downloaded by the 2026-12-14 owner-decision activity; no PATH, system, Git identity or repository configuration was changed. An approval-dependent persistent Python environment remains pending, using Python 3.14.7 as the owner-selected candidate and a separately approved, pinned dependency set. Other proposed items (PowerShell 7/WinGet, Docker/WSL configuration) remain subject to exact necessity and owner approval. Handbook V3.0 is now owner-confirmed authoritative; SET-003/004 settings and SET-006 runtime gates remain open.

SET-007 handover: Git is available; identity/authentication/editor integration require separate verification. No commit or push performed; environment completion not established.
