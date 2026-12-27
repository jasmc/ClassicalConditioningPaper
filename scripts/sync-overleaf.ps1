# Compatibility entry point. Preview locally unless explicitly publishing from main.
param(
    [Parameter(Mandatory = $true)][string]$Commit,
    [string]$PreviousCommit = '',
    [switch]$Apply
)
$ErrorActionPreference = 'Stop'
Push-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
try {
    $python = '../Analysis/.venv/Scripts/python.exe'
    if (-not (Test-Path -LiteralPath $python)) { $python = 'python' }
    $options = @('--commit', $Commit)
    if ($Apply) {
        & $python -B scripts/check.py --commit $Commit --base $PreviousCommit
        if ($LASTEXITCODE) { throw 'Manuscript structure check failed.' }
        $options += @('--apply', '--base', $PreviousCommit)
    }
    & $python -B scripts/overleaf.py @options
    if ($LASTEXITCODE) { throw 'Overleaf check failed.' }
} finally {
    Pop-Location
}
