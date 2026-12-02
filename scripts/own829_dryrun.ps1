# #829: run one session's own-strategy engines as a DRY RUN (records orders, sends none) on a CrossTrade practice account.
# Each engine gets its own journal; all share one hedge registry (no two hold opposite sides at once).
# Start 5 minutes before the session opens (New York time): ASIA 19:55, LONDON 02:55, NY 09:25.
# Needs NinjaTrader 8 + the CrossTrade Add-On open, and CROSSTRADE_API_KEY saved (scripts\crosstrade_test.ps1 -Step savekey).
# NOT tested on Windows here; send back any error it prints.
#
#   powershell -ExecutionPolicy Bypass -File scripts\own829_dryrun.ps1 -Session NY -Account Sim101
#
param(
    [ValidateSet("ASIA", "LONDON", "NY")] [string]$Session = "NY",
    [string]$Account = "Sim101",
    [string]$NqInstrument = "MNQ 12-26",
    [string]$EsInstrument = "MES 12-26",
    [string]$Preset = "LucidFlex 50K",
    [switch]$Funded,   # funded Lucid account: apply Lucid's scaling plan (20/30/40 micros; #842)
    [switch]$Live      # send real orders (asks you to type LIVE first). Default: dry run, nothing sent.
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
$env:BRIDGE_PRESET = $Preset
$env:BRIDGE_USE_GUARD = "0"
$env:BRIDGE_SCALING_PLAN = $(if ($Funded) { "1" } else { "0" })
$env:BRIDGE_HEDGE_REGISTRY = "$PWD\data\hedge_own829.json"

# session -> engines (strategy, market, instrument)
$engines = @{
    "ASIA"   = @(@("session_orb_ASIA_30", "NQ", $NqInstrument));
    "LONDON" = @(@("session_orb_LONDON_30", "NQ", $NqInstrument), @("session_orb_ES_LONDON_30", "ES", $EsInstrument));
    "NY"     = @(@("session_orb_NY_15", "NQ", $NqInstrument), @("session_orb_ES_NY_15", "ES", $EsInstrument))
}
$liveArg = @()
if ($Live) {
    $ok = Read-Host "LIVE mode sends real orders to account $Account. Type LIVE to continue"
    if ($ok -ne "LIVE") { throw "Not confirmed; nothing started." }
    $liveArg = @("--live")
}
$env:BRIDGE_NEWS_FILE = "$PWD\data\public\fomc_calendar.json"
$procs = @()
foreach ($e in $engines[$Session]) {
    $env:BRIDGE_STRATEGY = $e[0]
    $env:BRIDGE_MARKET = $e[1]
    $env:CROSSTRADE_INSTRUMENT = $e[2]
    $journal = "data\journal_own829_$($e[0]).jsonl"
    $log = "data\own829_$($e[0]).log"
    # Each child inherits the variables set just above (strategy, market, instrument).
    $procs += Start-Process -FilePath "uv" -ArgumentList (@("run", "python", "-m", "bridge.live", "--journal", $journal, "--risk", "900") + $liveArg) `
        -RedirectStandardOutput $log -RedirectStandardError "$log.err" -NoNewWindow -PassThru
    Write-Host "started $($e[0]) on $($e[1]) ($($e[2])), pid $($procs[-1].Id), journal $journal"
}
Write-Host "`nRunning $(if ($Live) {'LIVE'} else {'as a dry run'}). Each engine stops by itself after its session's flat time. Waiting..."
$procs | Wait-Process
foreach ($p in $procs) { Write-Host "pid $($p.Id) exit $($p.ExitCode)" }
Write-Host "Send the data\journal_own829_*.jsonl files back to Claude (or commit them under docs\jx_runs)."
