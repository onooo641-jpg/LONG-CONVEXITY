# One-off check before any live Topstep run: does the bot's stop-loss rest in TopstepX as a real STOP order?
# PRACTICE account only (the bot refuses any account whose name does not start with PRAC). It buys 1 MNQ, checks the
# stop and target, then closes everything. Takes about 30 seconds; run it while the market is open (Sun-Fri,
# not 17:00-18:00 ET).
#
#   powershell -ExecutionPolicy Bypass -File scripts\topstep_bracket_check.ps1 -AccountId <practice account id>
#
# If it says FAILED with "position gone", run it again with -StopType 4. If that says OK, set the Windows USER
# variable TOPSTEPX_STOP_BRACKET_TYPE=4 so the bot always sends that, and tell Claude.
param(
    [Parameter(Mandatory = $true)] [string]$AccountId,
    [ValidateSet("1", "4")] [string]$StopType = ""
)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
New-Item -ItemType Directory -Force data | Out-Null
if (Test-Path "$env:USERPROFILE\.local\bin\uv.exe") { $env:Path = "$env:USERPROFILE\.local\bin;$env:Path" }
foreach ($v in "TOPSTEPX_USERNAME", "TOPSTEPX_API_KEY", "TOPSTEPX_STOP_BRACKET_TYPE") {
    $val = [Environment]::GetEnvironmentVariable($v, "User")
    if ($val) { Set-Item -Path "env:$v" -Value $val }
    elseif ($v -ne "TOPSTEPX_STOP_BRACKET_TYPE") { throw "$v is not saved as a Windows USER variable yet." }
}
if ($StopType) { $env:TOPSTEPX_STOP_BRACKET_TYPE = $StopType }
$env:BRIDGE_BROKER = "topstepx"
$env:TOPSTEPX_ACCOUNT_ID = $AccountId
$env:BRIDGE_PRESET = "Topstep 50K"
& uv run python -m bridge.live --bracket-test --journal data\journal_topstep_bracket_check.jsonl
Write-Host "Send data\journal_topstep_bracket_check.jsonl back to Claude (or commit it under docs\jx_runs)."
