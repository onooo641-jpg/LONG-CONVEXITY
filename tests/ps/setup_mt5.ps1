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

Check 'funded file: no payout' (Get-Funded 0 3) '2'
Check 'funded file: first payout' (Get-Funded 420 3) '3'
Check 'funded file: far ahead' (Get-Funded 470 3) '4'

# no MT5 on the PC: START installs it
$Offline = $true
$t = Select-Terminal
$root = $t.Root; $Terminal = $root
Close-Terminal $t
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
function Go($n, $fake, $ans, $stage, $risk, $challenges) {
    Write-Host "== $n"
    $script:Fake = @{ connected = 1; robots_account = 1; account_trading = 1 } + $fake; $script:Answers = @($ans)
    Invoke-Start
    $g = Get-Stage $t
    Check "$n stage" $g['stage'] $stage
    Check "$n accounts counted" $g['challenges'] $challenges
    Check "$n settings" ((@(Starts)[-1]) -match [regex]::Escape($risk)) 'True'
    Check "$n running" (Test-Bot $t) 'True'
    Check "$n one bot" (@(Starts).Count) $script:want
    Check "$n no question left" @($script:Answers | Where-Object { $_ }).Count 0
}
try {
    $want = 1
    Go 'trial' @{ account = 'A'; balance = 10000 } @('N') '1' 'risk 1.40 challenge' 1
    $want = 2; Go 'clicked again, nothing new' @{ account = 'A'; balance = 10120 } @() '1' 'risk 1.40 challenge' 1
    $want = 1; Go 'bought account' @{ account = 'B'; balance = 10000 } @('N') '1' 'risk 1.40 challenge' 2
    Add-Content $jf '2026.12.20 15:00:00,2026.12.20 10:00:00,x,exit,stop,1,-140.00,9010.00,9010.00,,,,,,'
    Check 'failed is shown' ((Get-Status @(Read-Journals) 10000).Say -like '*FAILED*') 'True'
    Go 'reset, same login' @{ account = 'B'; balance = 10000 } @() '1' 'risk 1.40 challenge' 3
    Go 'passed' @{ account = 'C'; balance = 10000 } @('Y') '2' 'risk 1.40 funded' 3
    $want = 2; Go 'funded, no payout yet' @{ account = 'C'; balance = 10200 } @('N') '2' 'risk 1.40 funded' 3
    $want = 1; Go 'first payout' @{ account = 'C'; balance = 10000 } @('Y', 'abc', '$250') '3' 'risk 1.10 funded' 3
    Go 'second payout, ahead' @{ account = 'C'; balance = 10000 } @('Y', '300') '4' 'risk 1.40 funded' 3
    # MT5 closed or restarted without the bot: the nightly check brings back exactly one
    Close-Terminal $t; $b = @(Starts).Count
    Start-Process $t.Exe; Start-Sleep 15
    Check 'nightly check' (Repair-Bot $t 30) 'restarted'
    Start-Sleep 10; Check 'exactly one came back' (@(Starts).Count - $b) 1
    Check 'one chart' @(Charts).Count 1
    Check 'wake-up set' ([bool](Get-ScheduledTask OpeningDriveNight -ErrorAction SilentlyContinue)) 'True'
    Write-Status
    $desk = [Environment]::GetFolderPath('Desktop'); $r = Get-Content (Join-Path $desk 'FOR_CLAUDE.txt') -Raw
    Check 'report' ($r -match 'contract_size=20.00' -and $r -match ',start,' -and $r -notmatch '(?m)^account=') 'True'
    Check 'status file' (Test-Path (Join-Path $desk 'BOT STATUS.txt')) 'True'
} catch { Write-Host "FAIL $($_.Exception.Message)  $($_.InvocationInfo.PositionMessage)"; $fail++ }
Get-ChildItem (Join-Path $t.Data 'logs\2*.log'), (Join-Path $t.Data 'MQL5\Logs\*.log') -ErrorAction SilentlyContinue | ForEach-Object { Write-Host "-- $($_.Name)"; Get-Content $_.FullName -Encoding Unicode | Select-String -Pattern 'Experts|config|set file|exit|rror' | Select-Object -Last 40 | ForEach-Object { Write-Host "   $_" } }
if ($fail) { throw "$fail checks failed" }
Write-Host 'ALL OK'
