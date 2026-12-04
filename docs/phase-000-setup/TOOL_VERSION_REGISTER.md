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
