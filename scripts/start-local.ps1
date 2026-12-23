param(
    [ValidateSet("v1", "v2")]
    [string]$Variant = "v1"
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$PythonExe = Join-Path $RepoRoot ".venv\Scripts\python.exe"
$ViteBin = Join-Path $RepoRoot "frontend\node_modules\vite\bin\vite.js"
$RuntimeDir = Join-Path $RepoRoot "runtime"
$PidFile = Join-Path $RuntimeDir "local-pids.json"

if (-not (Test-Path $PythonExe)) {
    throw "Missing Python virtual environment at $PythonExe"
}
if (-not (Test-Path $ViteBin)) {
    throw "Missing frontend dependencies at $ViteBin. Run 'npm install' in frontend/ first."
}
if (Test-Path $PidFile) {
    throw "Existing PID file found at $PidFile. Run scripts/stop-local.ps1 first."
}

foreach ($port in @(8765, 8000, 5173)) {
    $client = New-Object System.Net.Sockets.TcpClient
    try {
        $iar = $client.BeginConnect("127.0.0.1", $port, $null, $null)
        if ($iar.AsyncWaitHandle.WaitOne(200)) {
            $client.EndConnect($iar)
            throw "Port $port is already in use on 127.0.0.1. Stop the existing service before starting MANORAX."
        }
    } catch [System.Net.Sockets.SocketException] {
        # Port is free
    } finally {
        $client.Dispose()
    }
}

New-Item -ItemType Directory -Force -Path $RuntimeDir | Out-Null

$env:MANORAX_DEMO_VARIANT = $Variant
$fixtureProc = Start-Process -FilePath $PythonExe -ArgumentList "-m", "uvicorn", "fixture.app:create_app", "--factory", "--host", "127.0.0.1", "--port", "8765" -WorkingDirectory $RepoRoot -PassThru
$backendProc = Start-Process -FilePath $PythonExe -ArgumentList "-m", "uvicorn", "manorax.api.app:create_app", "--factory", "--host", "127.0.0.1", "--port", "8000" -WorkingDirectory $RepoRoot -PassThru
$frontendProc = Start-Process -FilePath "node" -ArgumentList $ViteBin, "--host", "127.0.0.1", "--port", "5173" -WorkingDirectory (Join-Path $RepoRoot "frontend") -PassThru

$pids = @{
    fixture = $fixtureProc.Id
    backend = $backendProc.Id
    frontend = $frontendProc.Id
}
$pids | ConvertTo-Json | Set-Content -Path $PidFile -Encoding UTF8

Write-Host "Started MANORAX local stack (fixture=$Variant):"
Write-Host "  Fixture : http://127.0.0.1:8765 (PID $($fixtureProc.Id))"
Write-Host "  Backend : http://127.0.0.1:8000 (PID $($backendProc.Id)) -- read bootstrap code from backend console"
Write-Host "  Frontend: http://127.0.0.1:5173 (PID $($frontendProc.Id))"
Write-Host "Stop only these owned processes with: .\scripts\stop-local.ps1"
