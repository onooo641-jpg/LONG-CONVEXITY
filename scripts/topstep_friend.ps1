# The friend's strategy (ltf_sweep) on one Topstep account through TopstepX, with Topstep's news rule (no new entry 5 min
# before to 1 min after FOMC; BRIDGE_NEWS_FILE) and the shared hedge registry (never opposite the Lucid engines).
# Default is a DRY RUN (records orders, sends none). -Live sends real orders after you type LIVE.
# Only after Topstep's written OK on the friend's strategy (support Q1). NOT tested on Windows here; send back any error.
#
#   powershell -ExecutionPolicy Bypass -File scripts\topstep_friend.ps1 -AccountId 123456
#   powershell -ExecutionPolicy Bypass -File scripts\topstep_friend.ps1 -AccountId 123456 -Funded -Live
#
param(
    [Parameter(Mandatory = $true)] [string]$AccountId,
    [string]$Preset = "Topstep 50K",
    [switch]$Funded,   # Express Funded Account: Topstep scaling plan (20/30/50 micros)
    [switch]$Live
)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
New-Item -ItemType Directory -Force data | Out-Null
if (Test-Path "$env:USERPROFILE\.local\bin\uv.exe") { $env:Path = "$env:USERPROFILE\.local\bin;$env:Path" }
foreach ($v in "TOPSTEPX_USERNAME", "TOPSTEPX_API_KEY") {
    $val = [Environment]::GetEnvironmentVariable($v, "User")
    if (-not $val) { throw "$v is not saved as a Windows USER variable yet." }
    Set-Item -Path "env:$v" -Value $val
}
$env:BRIDGE_BROKER = "topstepx"
$env:TOPSTEPX_ACCOUNT_ID = $AccountId
$env:BRIDGE_PRESET = $Preset
$env:BRIDGE_STRATEGY = "ltf_sweep"
$env:BRIDGE_USE_GUARD = "0"
$env:BRIDGE_SCALING_PLAN = $(if ($Funded) { "1" } else { "0" })
$env:BRIDGE_NEWS_FILE = "$PWD\data\public\fomc_calendar.json"
$env:BRIDGE_HEDGE_REGISTRY = "$PWD\data\hedge_own829.json"
$args2 = @("run", "python", "-m", "bridge.live", "--journal", "data\journal_topstep_friend.jsonl", "--risk", "900")
if ($Live) {
    $ok = Read-Host "LIVE mode sends real orders to Topstep account $AccountId. Type LIVE to continue"
    if ($ok -ne "LIVE") { throw "Not confirmed; nothing started." }
    $args2 += "--live"
}
Write-Host "Starting the friend's strategy on Topstep account $AccountId ($(if ($Live) {'LIVE'} else {'dry run'}))..."
& uv @args2
Write-Host "Done. Send data\journal_topstep_friend.jsonl back to Claude (or commit it under docs\jx_runs)."
