# #822: run the 5 own-strategy engines side by side, as a DRY RUN (records orders, sends none), on one CrossTrade account.
# One engine per strategy, each with its own journal, all sharing one hedge registry (no two hold opposite sides at once).
# Start before 06:55 New York: the own strategies can enter from 07:00. Needs NinjaTrader 8 + CrossTrade Add-On open,
# and CROSSTRADE_API_KEY saved (scripts\crosstrade_test.ps1 -Step savekey). NOT tested on Windows here; report anything odd.
#
#   powershell -ExecutionPolicy Bypass -File scripts\own822_dryrun.ps1 -Account Sim101
#
param(
    [string]$Account = "Sim101",
    [string]$Instrument = "MNQ 12-26",
    [string]$Preset = "LucidFlex 50K"
)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
New-Item -ItemType Directory -Force data | Out-Null
if (Test-Path "$env:USERPROFILE\.local\bin\uv.exe") { $env:Path = "$env:USERPROFILE\.local\bin;$env:Path" }
$key = [Environment]::GetEnvironmentVariable("CROSSTRADE_API_KEY", "User")
if (-not $key) { throw "CROSSTRADE_API_KEY is not saved yet: run scripts\crosstrade_test.ps1 -Step savekey first." }
$env:CROSSTRADE_API_KEY = $key
$env:BRIDGE_BROKER = "crosstrade"
$env:CROSSTRADE_ACCOUNT = $Account
$env:CROSSTRADE_INSTRUMENT = $Instrument
$env:BRIDGE_PRESET = $Preset
$env:BRIDGE_USE_GUARD = "0"
$env:BRIDGE_HEDGE_REGISTRY = "$PWD\data\hedge_own822.json"

$strategies = "silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "sfp_reversal"
$procs = @()
foreach ($s in $strategies) {
    $env:BRIDGE_STRATEGY = $s
    $journal = "data\journal_own822_$s.jsonl"
    $log = "data\own822_$s.log"
    # Each child inherits the variables set above, including its own BRIDGE_STRATEGY.
    $procs += Start-Process -FilePath "uv" -ArgumentList @("run", "python", "-m", "bridge.live", "--journal", $journal, "--risk", "900") `
        -RedirectStandardOutput $log -RedirectStandardError "$log.err" -NoNewWindow -PassThru
    Write-Host "started $s (pid $($procs[-1].Id)), journal $journal"
}
Write-Host "`nAll 5 running as a dry run. Each stops by itself once its day is done. Waiting..."
$procs | Wait-Process
foreach ($p in $procs) { Write-Host "pid $($p.Id) exit $($p.ExitCode)" }
Write-Host "Send the five data\journal_own822_*.jsonl files back to Claude (or commit them under docs\jx_runs)."
