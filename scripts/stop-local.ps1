param(
    [string]$PidFile = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
if ([string]::IsNullOrWhiteSpace($PidFile)) {
    $PidFile = Join-Path $RepoRoot "runtime\local-pids.json"
}

if (-not (Test-Path $PidFile)) {
    Write-Host "No tracked MANORAX local PID file found at $PidFile."
    exit 0
}

$raw = Get-Content -Path $PidFile -Raw | ConvertFrom-Json
$services = $raw.services

foreach ($name in @("frontend", "backend", "fixture")) {
    $entry = $null
    if ($services) {
        $entry = $services.$name
    } else {
        # Legacy flat PID format fallback: refuse blind termination without identity metadata
        $legacyPid = $raw.$name
        if ($legacyPid) {
            Write-Warning "Skipping $name (PID $legacyPid): legacy PID record lacks start_time_utc/executable ownership metadata."
        }
        continue
    }

    if (-not $entry -or -not $entry.pid -or -not $entry.start_time_utc -or -not $entry.executable) {
        continue
    }

    $procId = [int]$entry.pid
    $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
    if (-not $proc) {
        continue
    }

    $actualStart = $proc.StartTime.ToUniversalTime().ToString("o")
    $actualPath = $proc.Path
    if ($actualStart -ne [string]$entry.start_time_utc -or $actualPath -ne [string]$entry.executable) {
        Write-Warning "Refusing to stop $name (PID $procId): process identity mismatch (expected $($entry.executable) @ $($entry.start_time_utc), found $actualPath @ $actualStart)."
        continue
    }

    Stop-Process -Id $procId -Force -ErrorAction SilentlyContinue
    Wait-Process -Id $procId -Timeout 5 -ErrorAction SilentlyContinue
    Write-Host "Stopped verified $name (PID $procId)."
}

Remove-Item -Path $PidFile -Force -ErrorAction SilentlyContinue
Write-Host "Removed $PidFile."
