param(
    [ValidateSet("v1", "v2")]
    [string]$Variant = "v1",
    [string]$RuntimeDir = "",
    [string]$DbPath = "",
    [string]$ArtifactsDir = "",
    [string]$PidFile = "",
    [int]$FixturePort = 8765,
    [int]$BackendPort = 8000,
    [int]$FrontendPort = 5173
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$PythonExe = Join-Path $RepoRoot ".venv\Scripts\python.exe"
$ViteBin = Join-Path $RepoRoot "frontend\node_modules\vite\bin\vite.js"

if ([string]::IsNullOrWhiteSpace($RuntimeDir)) {
    $RuntimeDir = Join-Path $RepoRoot "runtime"
}
if ([string]::IsNullOrWhiteSpace($DbPath)) {
    $DbPath = Join-Path $RuntimeDir "manorax.db"
}
if ([string]::IsNullOrWhiteSpace($ArtifactsDir)) {
    $ArtifactsDir = Join-Path $RuntimeDir "artifacts"
}
if ([string]::IsNullOrWhiteSpace($PidFile)) {
    $PidFile = Join-Path $RuntimeDir "local-pids.json"
}

if (-not (Test-Path $PythonExe)) {
    throw "Missing Python virtual environment at $PythonExe"
}
if (-not (Test-Path $ViteBin)) {
    throw "Missing frontend dependencies at $ViteBin. Run 'npm install' in frontend/ first."
}
if (Test-Path $PidFile) {
    throw "Existing PID file found at $PidFile. Run scripts/stop-local.ps1 first."
}

foreach ($port in @($FixturePort, $BackendPort, $FrontendPort)) {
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
New-Item -ItemType Directory -Force -Path $ArtifactsDir | Out-Null

$started = @()
$prevVariant = $env:MANORAX_DEMO_VARIANT
$prevDb = $env:MANORAX_DB_PATH
$prevArt = $env:MANORAX_ARTIFACTS_DIR
$prevVitePort = $env:MANORAX_VITE_PORT
$prevApiTarget = $env:MANORAX_API_TARGET

function Wait-HttpReady {
    param([string]$Url, [int]$TimeoutSeconds = 20)
    $deadline = [DateTime]::UtcNow.AddSeconds($TimeoutSeconds)
    while ([DateTime]::UtcNow -lt $deadline) {
        try {
            $resp = Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 2
            if ($resp.StatusCode -eq 200) {
                return
            }
        } catch {
            Start-Sleep -Milliseconds 150
        }
    }
    throw "Service failed readiness check at $Url within ${TimeoutSeconds}s."
}

function Get-OwnedRecord {
    param([string]$Role, [System.Diagnostics.Process]$Proc)
    $Proc.Refresh()
    return @{
        role           = $Role
        pid            = $Proc.Id
        start_time_utc = $Proc.StartTime.ToUniversalTime().ToString("o")
        executable     = $Proc.Path
        runtime_dir    = $RuntimeDir
    }
}

try {
    $env:MANORAX_DEMO_VARIANT = $Variant
    $env:MANORAX_DB_PATH = $DbPath
    $env:MANORAX_ARTIFACTS_DIR = $ArtifactsDir
    $env:MANORAX_VITE_PORT = "$FrontendPort"
    $env:MANORAX_API_TARGET = "http://127.0.0.1:$BackendPort"

    $fixtureProc = Start-Process -FilePath $PythonExe -ArgumentList "-m", "uvicorn", "fixture.app:create_app", "--factory", "--host", "127.0.0.1", "--port", "$FixturePort" -WorkingDirectory $RepoRoot -PassThru
    $started += $fixtureProc
    Wait-HttpReady -Url "http://127.0.0.1:$FixturePort/health" -TimeoutSeconds 20

    $backendProc = Start-Process -FilePath $PythonExe -ArgumentList "-m", "uvicorn", "manorax.api.app:create_app", "--factory", "--host", "127.0.0.1", "--port", "$BackendPort" -WorkingDirectory $RepoRoot -PassThru
    $started += $backendProc
    Wait-HttpReady -Url "http://127.0.0.1:$BackendPort/api/v1/health" -TimeoutSeconds 20

    $frontendProc = Start-Process -FilePath "node" -ArgumentList $ViteBin, "--host", "127.0.0.1", "--port", "$FrontendPort" -WorkingDirectory (Join-Path $RepoRoot "frontend") -PassThru
    $started += $frontendProc
    Wait-HttpReady -Url "http://127.0.0.1:$FrontendPort/" -TimeoutSeconds 25

    $ownership = @{
        schema_version = "1.0"
        runtime_dir    = $RuntimeDir
        db_path        = $DbPath
        artifacts_dir  = $ArtifactsDir
        services       = @{
            fixture  = (Get-OwnedRecord -Role "fixture" -Proc $fixtureProc)
            backend  = (Get-OwnedRecord -Role "backend" -Proc $backendProc)
            frontend = (Get-OwnedRecord -Role "frontend" -Proc $frontendProc)
        }
    }
    $jsonText = $ownership | ConvertTo-Json -Depth 4
    [System.IO.File]::WriteAllText($PidFile, $jsonText, [System.Text.UTF8Encoding]::new($false))

    Write-Host "Started MANORAX local stack (fixture=$Variant):"
    Write-Host "  Fixture : http://127.0.0.1:$FixturePort (PID $($fixtureProc.Id))"
    Write-Host "  Backend : http://127.0.0.1:$BackendPort (PID $($backendProc.Id)) -- read bootstrap code from backend console"
    Write-Host "  Frontend: http://127.0.0.1:$FrontendPort (PID $($frontendProc.Id))"
    Write-Host "Stop only these owned processes with: .\scripts\stop-local.ps1 -PidFile `"$PidFile`""
} catch {
    foreach ($p in $started) {
        if ($p -and -not $p.HasExited) {
            Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
        }
    }
    throw
} finally {
    $env:MANORAX_DEMO_VARIANT = $prevVariant
    $env:MANORAX_DB_PATH = $prevDb
    $env:MANORAX_ARTIFACTS_DIR = $prevArt
    $env:MANORAX_VITE_PORT = $prevVitePort
    $env:MANORAX_API_TARGET = $prevApiTarget
}
