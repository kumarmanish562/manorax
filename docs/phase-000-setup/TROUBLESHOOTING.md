# SET-006 Environment Troubleshooting Notes

## PowerShell script policy

Calling `npm` selected `npm.ps1` and was blocked by the current execution policy. Use the installed `npm.cmd` shim for read-only version/runtime commands. No policy was changed.

## Python command paths

Direct `pip.exe` execution was blocked by Application Control. `python -m pip --version` worked. Python 3.14.7 is installed while the provisional target is 3.13.x; do not change versions until handbook compatibility and owner approval are established.

## Restricted system queries

WMI/CIM queries returned access denied, and `wsl --status` returned `Wsl/E_ACCESSDENIED`. This may reflect the managed execution context; it does not prove the host lacks those capabilities.

## Docker

Docker CLI reports 29.9.3 but emitted a warning that its user configuration could not be read. The configuration was not inspected. Engine availability, Compose, and container execution remain unverified. Docker daemon/image actions require approval if they download or start resources.

## Codex and Antigravity

The Codex CLI binary is present under the Antigravity extension directory, but its version command warned that it could not create PATH aliases because it could not find a home directory. CLI presence alone does not verify the Antigravity UI integration or its permissions. Do not expose credentials or loosen sandbox controls to troubleshoot.
