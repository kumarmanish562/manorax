$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$PidFile = Join-Path $RepoRoot "runtime\local-pids.json"

if (-not (Test-Path $PidFile)) {
    Write-Host "No tracked MANORAX local PID file found at $PidFile."
    exit 0
}

$pids = Get-Content -Path $PidFile -Raw | ConvertFrom-Json
foreach ($name in @("frontend", "backend", "fixture")) {
    $procId = $pids.$name
    if ($procId) {
        $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
        if ($proc) {
            Stop-Process -Id $procId -Force -ErrorAction SilentlyContinue
            Write-Host "Stopped $name (PID $procId)."
        }
    }
}

Remove-Item -Path $PidFile -Force -ErrorAction SilentlyContinue
Write-Host "Removed $PidFile."
