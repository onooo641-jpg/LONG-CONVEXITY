# START.bat's work on a real MT5 without any login: a custom US100 stands in for the broker's symbol
$ErrorActionPreference = 'Stop'
$dir = $args[0]                                                        # the unpacked ZIP
. (Join-Path $dir 'setup.ps1')
$fail = 0
function Check($n, $got, $want) { if ("$got" -ne "$want") { Write-Host "FAIL $n : got $got, want $want"; $script:fail++ } else { Write-Host "ok   $n" } }

# plain functions
function L($day, $ev, $a, $b, $c, $d) { "$day 14:35:01,$day 09:35:01,A,$ev,$a,$b,$c,$d,,,,,," }
Check 'size 10K' (Get-Size 10850) 10000
Check 'size 100K' (Get-Size 99000) 100000
Check 'size odd' (Get-Size 7300) 0
Check 'set size' ((Convert-Set "A=1`r`nInpAccountSize=10000.0`r`nB=2`r`n" 100000) -replace "`r`n", '|') 'A=1|InpAccountSize=100000.0|B=2|'
$s = Get-Status @((L '2026.12.28' 'exit' 'stop' '25000' '-141.20' '9858.80'), (L '2026.12.29' 'exit' 'target' '25000' '1130.00' '10988.80')) 10000
Check 'status sum' "$($s.Trades) $($s.Sum) $($s.Balance)" '2 988.8 10988.8'
Check 'status passed' ((Get-Status @((L '2026.12.28' 'skip' 'challenge target reached: wait for the funded account')) 10000).Say -like 'TARGET REACHED*') 'True'
Check 'status payout' ((Get-Status @((L '2026.12.28' 'skip' 'payout secured: paused until it is paid')) 10000).Say -like 'PAYOUT READY*') 'True'
Check 'status failed' ((Get-Status @((L '2026.12.28' 'exit' 'stop' '1' '-140' '9001')) 10000).Say -like '*FAILED*') 'True'

# install MT5 as a normal user would
$exe = "$env:RUNNER_TEMP\mt5setup.exe"
Invoke-WebRequest -Uri 'https://download.mql5.com/cdn/web/metaquotes.software.corp/mt5/mt5setup.exe' -OutFile $exe -UseBasicParsing
$p = Start-Process $exe -ArgumentList '/auto' -PassThru
$root = 'C:\Program Files\MetaTrader 5'
for ($i = 0; $i -lt 60 -and -not (Test-Path "$root\metaeditor64.exe"); $i++) { Start-Sleep 5 }
Start-Sleep 40
Get-Process terminal64 -ErrorAction SilentlyContinue | Stop-Process -Force
Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
if (-not @(Get-Terminals).Count) { $x = Start-Process "$root\terminal64.exe" -PassThru; Start-Sleep 60; Stop-Process -Id $x.Id -Force; Start-Sleep 3 }
$t = @(Get-Terminals)[0]
Write-Host "terminal $($t.Root) data $($t.Data)"

# the stand-in symbol
$mq = Join-Path $t.Data 'MQL5\Scripts\MakeSym.mq5'
Set-Content $mq @'
void OnStart() { CustomSymbolCreate("US100", "Test"); CustomSymbolSetInteger("US100", SYMBOL_DIGITS, 2); CustomSymbolSetDouble("US100", SYMBOL_TRADE_CONTRACT_SIZE, 20); CustomSymbolSetDouble("US100", SYMBOL_VOLUME_STEP, 0.01);
  MqlRates r[1]; ZeroMemory(r[0]); r[0].time = D'2026.12.01 10:00'; r[0].open = r[0].high = r[0].low = r[0].close = 25000; r[0].tick_volume = 1; CustomRatesUpdate("US100", r); SymbolSelect("US100", true); }
'@
Start-Process "$root\metaeditor64.exe" -ArgumentList "/compile:`"$mq`"" -Wait
[IO.File]::WriteAllLines("$env:RUNNER_TEMP\sym.ini", [string[]]@('[StartUp]', 'Script=MakeSym', 'Symbol=EURUSD', 'Period=M1', 'ShutdownTerminal=1'), [Text.Encoding]::Unicode)
$x = Start-Process $t.Exe -ArgumentList "/config:`"$env:RUNNER_TEMP\sym.ini`"" -PassThru
if (-not $x.WaitForExit(120000)) { Stop-Process -Id $x.Id -Force }

$files = Join-Path $t.Data 'MQL5\Files'; $jf = Join-Path $files 'opening_drive_journal.csv'
function Starts { @(@(Read-Journals) | Where-Object { $_ -match ',start,' }) }
function Charts { @(Get-ChildItem (Join-Path $t.Data 'MQL5\Profiles\Charts\OpeningDrive_*') | Sort-Object Name | Select-Object -Last 1 | Get-ChildItem -Filter *.chr) }
$Offline = $true; $Yes = $true; $NoWake = $true; $Terminal = $t.Root
try {
    foreach ($k in '1', '2') {
        Set-Stage $k
        Get-Content (Join-Path $files 'pc_probe.txt') | ForEach-Object { Write-Host "   probe $_" }
        Check "stage $k one start" @(Starts).Count 1
        Write-Host "   $(@(Starts)[0])"
        Check "stage $k bot running" (Repair-Bot $t) 'running'
        Close-Terminal $t
        # MT5 opened by hand after a restart, then the nightly check
        Start-Process $t.Exe; Start-Sleep 20
        Write-Host "   bot back by itself after a normal start: $(Test-Bot $t); charts $(@(Charts).Count)"
        Check "stage $k bot there after the nightly check" ((Repair-Bot $t 30) -in 'running', 'restarted') 'True'
        Close-Terminal $t
        $b = @(Starts).Count
        Check "stage $k started from closed" (Repair-Bot $t) 'restarted'
        Start-Sleep 15
        Check "stage $k exactly one bot" (@(Starts).Count - $b) 1
        Check "stage $k same settings" (@(Starts)[-1] -match $(if ($k -eq '1') { 'risk 1\.40 challenge' } else { 'risk 1\.40 funded' })) 'True'
        Close-Terminal $t
        foreach ($c in Charts) { $x = Get-Content $c.FullName -Raw; Write-Host ("   chart " + (([regex]::Matches($x, '(?m)^(symbol|name|expertmode|InpAccountSize|InpIsFunded|InpEvalRiskPct|InpRiskPct)=.*$') | ForEach-Object { $_.Value.Trim() }) -join ' | ')) }
        Select-String -Path (Join-Path $t.Data 'config\common.ini') -Pattern '^(AllowLiveTrading|Enabled|Account|Profile|ProfileLast)=' -Encoding unicode | ForEach-Object { Write-Host "   common.ini $($_.Line)" }
    }
    Check 'old log kept' @(Get-ChildItem (Join-Path $files 'opening_drive_journal_*.csv')).Count 1
    $r = New-Report; Check 'report' ((Get-Content $r -Raw) -match 'contract_size=20.00' -and (Get-Content $r -Raw) -match ',start,') 'True'
    Write-Status; Check 'status file' (Test-Path (Join-Path ([Environment]::GetFolderPath('Desktop')) 'BOT STATUS.txt')) 'True'
} catch { Write-Host "FAIL $($_.Exception.Message)  $($_.InvocationInfo.PositionMessage)"; $fail++ }
Get-ChildItem (Join-Path $t.Data 'logs\2*.log'), (Join-Path $t.Data 'MQL5\Logs\*.log') -ErrorAction SilentlyContinue | ForEach-Object { Write-Host "-- $($_.Name)"; Get-Content $_.FullName -Encoding Unicode | Select-String -Pattern 'Experts|config|set file|exit|rror' | Select-Object -Last 40 | ForEach-Object { Write-Host "   $_" } }
if ($fail) { throw "$fail checks failed" }
Write-Host 'ALL OK'
