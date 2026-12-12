# MNR-003.01 Repository and Environment Inspection

**Date:** 2026-12-12. **Branch:** `dev`. **Initial worktree:** clean at `5eab89f11772936d49a29970c8bc7302ea94f46d` (`docs(research): prepare conditional market gap analysis`).

## Repository sources inspected

Repository development contract/AGENTS instructions, master project instructions, phase handover protocol, proposed stack, project charter, Phase 000 handover/environment records, Handbook verification, MNR-002 handover and feasibility inputs, market-gap and competitor comparison documents, proposed MVP scope, dependency register, research and experiment registers, task tracker, conflict register and evidence indexes.

The original Handbook PDF is not in the repository. Its prior inspection record is available, but provenance/completeness and authority remain pending (DEP-001). The prior handover and formal Phase 001 entry are not accepted (DEP-002). MNR identifiers remain owner-prompt administrative labels pending source reconciliation (DEP-013).

## Available environment observations

| Check | Result |
|---|---|
| Repository | `M:\SpringBoot\Project\manorax` |
| Git / branch | Git 2.56.1.windows.2; `dev` |
| Node.js / npm | Node v24.21.0; `npm.cmd` 11.19.0. The PowerShell `npm` shim is blocked by execution policy; no install attempted. |
| Python | `python` and `py` report Python 3.14.7. |
| OS registry metadata | ProductName `Windows 10 Home Single Language`; DisplayVersion `26H2`; build `26300.10251`. These values are internally inconsistent and OS support classification remains UNVERIFIED. |
| Chrome | Executable found at standard Program Files path; file version 158.0.8127.108. Browser not launched. |
| Edge | `Get-Command msedge` not found; checked standard Program Files path absent. |
| WSL | `wsl.exe` exists; `wsl --status` failed with `Wsl/E_ACCESSDENIED`. Usable distribution/status not verified. |
| Python packages | `python -m pip show playwright pydantic pytest`: all three packages not found. |
| Project virtual environment | No root `.venv`, `venv` or `env` directory found. Other directories were not inspected. |

No software was installed, system configuration changed, browser session opened, or experiment executed.
