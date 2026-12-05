[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$script:results = [System.Collections.Generic.List[object]]::new()

function Add-Check {
    param([string]$Name, [string]$Status, [string]$Version, [string]$Details, [bool]$Mandatory)
    $script:results.Add([pscustomobject]@{Name=$Name; Status=$Status; Version=$Version; Mandatory=$Mandatory; Details=$Details})
}

function Read-Version {
    param([string]$Command, [string[]]$Arguments=@('--version'))
    $ErrorActionPreference = 'Continue'
    $cmd = Get-Command $Command -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $cmd) { return $null }
    try {
        $output = @(& $cmd.Source @Arguments 2>$null)
        if ($LASTEXITCODE -ne 0) { return $null }
        return ([string]($output | Select-Object -First 1)).Replace([string][char]0, '')
    } catch { return $null }
}

$windowsVersion = [Environment]::OSVersion.Version
if ($windowsVersion.Major -ge 10) { Add-Check 'Windows' 'INSTALLED_VERSION_REVIEW_REQUIRED' $windowsVersion.ToString() 'Windows runtime detected; supported Windows 11 release not verified.' $true }
else { Add-Check 'Windows' 'INSTALLED_VERSION_REVIEW_REQUIRED' $windowsVersion.ToString() 'Windows 11 target not confirmed.' $true }

$toolSpecs = @(
    @{Name='PowerShell 7'; Command='pwsh'; Args=@('-NoLogo','-NoProfile','-Command','$PSVersionTable.PSVersion.ToString()'); Mandatory=$true},
    @{Name='WinGet'; Command='winget'; Args=@('--version'); Mandatory=$true},
    @{Name='Git'; Command='git'; Args=@('--version'); Mandatory=$true},
    @{Name='Node.js'; Command='node'; Args=@('--version'); Mandatory=$true},
    @{Name='npm'; Command='npm.cmd'; Args=@('--version'); Mandatory=$true},
    @{Name='Python'; Command='python'; Args=@('--version'); Mandatory=$true},
    @{Name='pip'; Command='python'; Args=@('-m','pip','--version'); Mandatory=$true},
    @{Name='Chrome'; Command='chrome'; Args=@('--version'); Mandatory=$true},
    @{Name='Docker'; Command='docker'; Args=@('--version'); Mandatory=$true},
    @{Name='WSL'; Command='wsl'; Args=@('--version'); Mandatory=$true},
    @{Name='GitHub CLI'; Command='gh'; Args=@('--version'); Mandatory=$false},
    @{Name='Codex CLI'; Command='codex.cmd'; Args=@('--version'); Mandatory=$false}
)

foreach ($spec in $toolSpecs) {
    $cmd = Get-Command $spec.Command -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($spec.Name -eq 'Chrome' -and -not $cmd) {
        $chromePaths = @(
            "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
            "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
            "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
        )
        $chromePath = $chromePaths | Where-Object { Test-Path $_ } | Select-Object -First 1
        if ($chromePath) { $cmd = Get-Item $chromePath }
    }
    if (-not $cmd) {
        $status = if ($spec.Mandatory) {'MISSING'} else {'OPTIONAL'}
        Add-Check $spec.Name $status '' "Command '$($spec.Command)' was not found on PATH." $spec.Mandatory
        continue
    }
    $version = ''
    try {
        if ($spec.Name -eq 'Chrome' -and $cmd -is [System.IO.FileInfo]) { $version = $cmd.VersionInfo.ProductVersion }
        else { $version = Read-Version -Command $cmd.Source -Arguments $spec.Args }
    } catch { $version = '' }
    $status = 'INSTALLED_VERSION_REVIEW_REQUIRED'
    if ($version) {
        $status = 'INSTALLED_VERSION_REVIEW_REQUIRED'
        if ($spec.Name -in @('Git','Node.js','npm','pip')) { $status = 'INSTALLED_AND_COMPATIBLE' }
        if ($spec.Name -eq 'PowerShell 7' -and $version -match '^7\.') { $status = 'INSTALLED_AND_COMPATIBLE' }
        if ($spec.Name -eq 'Python' -and $version -match 'Python 3\.13\.') { $status = 'INSTALLED_AND_COMPATIBLE' }
        if ($spec.Name -eq 'Python' -and $version -notmatch 'Python 3\.13\.') { $status = 'INSTALLED_VERSION_REVIEW_REQUIRED' }
        if ($spec.Name -eq 'Node.js' -and $version -notmatch '^v24\.') { $status = 'INSTALLED_VERSION_REVIEW_REQUIRED' }
        if ($spec.Name -eq 'Git' -and $version -notmatch 'git version 2\.') { $status = 'INSTALLED_VERSION_REVIEW_REQUIRED' }
    }
    Add-Check $spec.Name $status $version 'Executable found. Version policy is provisional pending Handbook V3.0.' $spec.Mandatory
}

$docker = Get-Command docker -ErrorAction SilentlyContinue
if ($docker) {
    try {
        $engine = & $docker.Source info --format '{{.ServerVersion}}' 2>$null
        if ($LASTEXITCODE -eq 0 -and $engine) { Add-Check 'Docker Engine' 'INSTALLED_AND_COMPATIBLE' ([string]$engine) 'Engine responded.' $false }
        else { Add-Check 'Docker Engine' 'CONFIGURATION_REQUIRED' '' 'Docker CLI exists but engine did not report a server version.' $true }
    } catch { Add-Check 'Docker Engine' 'BLOCKED' '' 'Docker engine query failed.' $true }
}

$results | Format-Table -AutoSize Name,Status,Version,Mandatory,Details | Out-String -Width 240 | Write-Output
$mandatoryFailures = @($results | Where-Object { $_.Mandatory -and $_.Status -notin @('INSTALLED_AND_COMPATIBLE') }).Count
if ($mandatoryFailures -gt 0) { exit 1 }
exit 0
