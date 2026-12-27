param(
  [Parameter(ValueFromRemainingArguments = $true)]
  [string[]]$SetupArgs
)

$ErrorActionPreference = "Stop"
foreach ($name in "python", "python3") {
  $py = Get-Command $name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($py) {
    & $py.Source -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>$null
    if ($LASTEXITCODE -eq 0) {
      & $py.Source (Join-Path $PSScriptRoot "setup.py") @SetupArgs
      exit $LASTEXITCODE
    }
  }
}
Write-Error "Python 3.10+ is required."
exit 1
