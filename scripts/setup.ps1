param(
  [Parameter(ValueFromRemainingArguments = $true)]
  [string[]]$SetupArgs
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) {
  $py = Get-Command python3 -ErrorAction SilentlyContinue
}
if (-not $py) {
  Write-Error "Python 3.10+ is required to run video-skills setup."
  exit 1
}

& $py.Source (Join-Path $scriptDir "setup.py") @SetupArgs
exit $LASTEXITCODE
