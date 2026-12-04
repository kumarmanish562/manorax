# SET-006 Development Environment Setup

**Status:** Inspection in progress; no software installed or system configuration changed.

## Provisional tool targets

The versions below come from the supplied SET-006 plan and remain provisional until Handbook V3.0 is available. Antigravity is the requested primary IDE; do not install VS Code or another IDE, and do not duplicate a functional Codex integration.

| Tool | Target / status |
| --- | --- |
| Windows | Supported Windows 11 release; exact release access check restricted |
| PowerShell | Stable 7.x; current session is Windows PowerShell 5.1 |
| WinGet | Current stable; command not found |
| Git | Current stable 2.x |
| Node.js / npm | Node 24.x LTS and compatible npm |
| Python / pip | Python 3.13.x and compatible pip |
| Chrome | Current stable |
| Docker / Compose | Current supported stable |
| WSL | WSL 2 |
| GitHub CLI | Optional |

See [TOOL_VERSION_REGISTER.md](TOOL_VERSION_REGISTER.md) for observed versions and classifications.

## Installation and configuration policy

This run was read-only. Before installing/updating software, changing PATH, enabling Windows features, or modifying system settings, request approval. Prefer vendor-published installation instructions. Do not change Git identity or create a GitHub repository in SET-006. Do not inspect personal browser data or secret-bearing configuration files.

## Pending installation/configuration plan

No commands below have been run. The handbook is still unavailable, so versions are provisional. WinGet is not currently available, therefore exact package metadata/version cannot yet be queried. If approved, first install/repair Microsoft App Installer (WinGet) from the Microsoft Store, then inspect each exact package with `winget show --id <ID> --exact` and confirm the resolved version before installing.

| Item | Current finding | Proposed source/action | Permission boundary |
| --- | --- | --- | --- |
| PowerShell 7 | PowerShell 5.1 present; `pwsh` absent | Official [PowerShell install guide](https://learn.microsoft.com/powershell/); after WinGet is available, inspect `Microsoft.PowerShell`, then `winget install --id Microsoft.PowerShell --exact`. | Owner approval before install; check elevation requirement shown by installer. |
| WinGet | Command absent | Microsoft Store → App Installer (official package); verify `winget --version` afterward. | Owner approval; Store/installer may require user confirmation. |
| Python 3.13 | Python 3.14.7 present; `py -3.13` reports no suitable runtime | Official [Python Windows downloads](https://www.python.org/downloads/windows/) or inspect exact `Python.Python.3.13` package before `winget install --id Python.Python.3.13 --exact`. | Owner approval; do not remove 3.14 or change PATH without separate approval. |
| Docker Engine | Docker CLI/Compose installed; daemon named pipe unavailable | Open existing Docker Desktop through its UI, review its startup/WSL backend status, then rerun `docker version`. Do not reinstall. | Owner action/approval for GUI start or system/backend changes; WSL/CIM access is currently restricted. |
| Playwright smoke dependencies | Package imports absent | After approval, in an isolated temporary venv run `python -m pip install fastapi sqlalchemy pydantic pytest playwright`, `python -m pip check`, then `python -m playwright install chromium`; run `scripts/smoke_playwright.py`. | Separate approval for package and browser downloads. No global install. |
| Docker hello-world | Not run | After engine is verified and image pull approved: `docker run --rm hello-world`. | Approval required before image download/container execution. |
| Antigravity/Codex UI | Existing Codex CLI binary observed; IDE interface/settings not accessible to shell audit | Owner verifies installed Antigravity version, integration, model, effort, sandbox, approval policy, and workspace access in the UI. | No credential inspection; do not loosen security. |

Chrome, Git, Node.js/npm, Docker CLI and Compose were observed, so no reinstall is proposed. WSL, hardware/virtualization details, Chrome extension Developer Mode, and exact Windows release support remain owner/system verification items.

## Current blockers

Windows CIM inventory and WSL status commands returned access denied. Docker CLI emitted an access-denied warning when trying to read its user configuration; no configuration contents were viewed. Antigravity UI state and Codex sandbox/approval settings are not visible from this shell session. Python dependency and Playwright browser checks require additional packages/downloads and have not been run.
