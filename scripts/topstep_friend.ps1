# The friend's strategy (ltf_sweep) on one Topstep account through TopstepX, with Topstep's news rule (no new entry 5 min
# before to 1 min after FOMC; BRIDGE_NEWS_FILE) and the shared hedge registry (never opposite the Lucid engines).
# Default is a DRY RUN (records orders, sends none). -Live sends real orders after you type LIVE.
# Only after Topstep's written OK on the friend's strategy (support Q1). NOT tested on Windows here; send back any error.
#
# -Strategy picks the setting: "original" (his, $900 risk; the default) or "W" (ltf_sweep#868W, $1,300 risk; the
# corrected AUDITW pick, docs/PREREG_AUDITW_20261207.md).
# Two bots: start this script twice, in two windows, on TWO DIFFERENT accounts (one -Strategy original, one -Strategy W).
# Each bot keeps its own journal. Both share the hedge registry, so neither enters opposite the other's open position
# (Topstep bans hedging across your accounts). Never run two bots on the same account: the backtest is one per account.
#
#   powershell -ExecutionPolicy Bypass -File scripts\topstep_friend.ps1 -AccountId 123456
#   powershell -ExecutionPolicy Bypass -File scripts\topstep_friend.ps1 -AccountId 123456 -Strategy W
#   powershell -ExecutionPolicy Bypass -File scripts\topstep_friend.ps1 -AccountId 123456 -Strategy W -Funded -Live
#
param(
    [Parameter(Mandatory = $true)] [string]$AccountId,
    [string]$Preset = "Topstep 50K",
    [ValidateSet("original", "W")] [string]$Strategy = "original",
    [switch]$Funded,   # Express Funded Account: Topstep scaling plan (20/30/50 micros)
    [switch]$Live
)
$ErrorActionPreference = "Stop"
$Model = @{ "original" = "ltf_sweep"; "W" = "ltf_sweep#868W" }[$Strategy]
$Risk = @{ "original" = "900"; "W" = "1300" }[$Strategy]
$Journal = $(if ($Strategy -eq "original") { "data\journal_topstep_friend.jsonl" } else { "data\journal_topstep_friend_W.jsonl" })
Set-Location (Split-Path $PSScriptRoot -Parent)
New-Item -ItemType Directory -Force data | Out-Null
# One bot per account: refuse if another bot on this computer already holds this account.
$Lock = "data\topstep_bot_$AccountId.lock"
if (Test-Path $Lock) {
    $held = Get-Content $Lock -ErrorAction SilentlyContinue
    $pidHeld = ($held -split " ")[0]
    if ($pidHeld -and (Get-Process -Id $pidHeld -ErrorAction SilentlyContinue)) {
        throw "Account $AccountId already has a bot running ($held). Use a different account for the second bot."
    }
}
Set-Content $Lock "$PID $Strategy"
if (Test-Path "$env:USERPROFILE\.local\bin\uv.exe") { $env:Path = "$env:USERPROFILE\.local\bin;$env:Path" }
foreach ($v in "TOPSTEPX_USERNAME", "TOPSTEPX_API_KEY") {
    $val = [Environment]::GetEnvironmentVariable($v, "User")
    if (-not $val) { throw "$v is not saved as a Windows USER variable yet." }
    Set-Item -Path "env:$v" -Value $val
}
# Set only if scripts\topstep_bracket_check.ps1 showed the stop needs type 4 (Stop).
$sbt = [Environment]::GetEnvironmentVariable("TOPSTEPX_STOP_BRACKET_TYPE", "User")
if ($sbt) { $env:TOPSTEPX_STOP_BRACKET_TYPE = $sbt }
$env:BRIDGE_BROKER = "topstepx"
$env:TOPSTEPX_ACCOUNT_ID = $AccountId
$env:BRIDGE_PRESET = $Preset
$env:BRIDGE_STRATEGY = $Model
$env:BRIDGE_USE_GUARD = "0"
$env:BRIDGE_SCALING_PLAN = $(if ($Funded) { "1" } else { "0" })
$env:BRIDGE_NEWS_FILE = "$PWD\data\public\fomc_calendar.json"
$env:BRIDGE_HEDGE_REGISTRY = "$PWD\data\hedge_own829.json"
$args2 = @("run", "python", "-m", "bridge.live", "--journal", $Journal, "--risk", $Risk)
if ($Live) {
    $ok = Read-Host "LIVE mode sends real orders to Topstep account $AccountId. Type LIVE to continue"
    if ($ok -ne "LIVE") { throw "Not confirmed; nothing started." }
    $args2 += "--live"
}
Write-Host "Starting the friend's strategy ($Strategy, `$$Risk risk) on Topstep account $AccountId ($(if ($Live) {'LIVE'} else {'dry run'}))..."
try { & uv @args2 } finally { Remove-Item $Lock -ErrorAction SilentlyContinue }
Write-Host "Done. Send $Journal back to Claude (or commit it under docs\jx_runs)."
