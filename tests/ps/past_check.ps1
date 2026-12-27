# CHECK.bat's work on a real MT5 without a login: an invented US100 with known mornings must give the known results, and the bot must come back
$ErrorActionPreference = 'Stop'
$dir = $args[0]                                                        # both ZIPs unpacked into one folder
. (Join-Path $dir 'check.ps1')
$fail = 0
function Check($n, $got, $want) { if ("$got" -ne "$want") { Write-Host "FAIL $n : got $got, want $want"; $script:fail++ } else { Write-Host "ok   $n" } }
$Offline = $true
$t = Select-Terminal; $Terminal = $t.Root
Close-Terminal $t
$mq = Join-Path $t.Data 'MQL5\Scripts\MakePast.mq5'
Set-Content $mq @'
void Add(MqlTick &k[], datetime t, double bid, double ask) { int n = ArraySize(k); ArrayResize(k, n + 1, 1000); ZeroMemory(k[n]); k[n].time = t; k[n].time_msc = (long)t * 1000; k[n].bid = bid; k[n].ask = ask; k[n].flags = TICK_FLAG_BID | TICK_FLAG_ASK; }
void OnStart()
  {
   CustomSymbolCreate("US100", "Test"); CustomSymbolSetInteger("US100", SYMBOL_DIGITS, 2); CustomSymbolSetDouble("US100", SYMBOL_POINT, 0.01); CustomSymbolSetDouble("US100", SYMBOL_TRADE_CONTRACT_SIZE, 20); CustomSymbolSetDouble("US100", SYMBOL_VOLUME_STEP, 0.01);
   SymbolSelect("US100", true);
   MqlRates r[]; MqlTick k[]; int days = 0;
   for(datetime d = (TimeLocal() / 86400 - 60) * 86400; days < 30; d += 86400)
     {
      MqlDateTime x; TimeToStruct(d, x); if(x.day_of_week == 0 || x.day_of_week == 6) continue;
      datetime s = d + 7 * 3600; int kind = days % 3; days++;
      for(int m = 540; m < 960; m++)
        {
         int n = ArraySize(r); ArrayResize(r, n + 1, 20000); ZeroMemory(r[n]);
         r[n].time = s + m * 60; r[n].open = 25000; r[n].close = m == 575 ? 25010 : 25000; r[n].high = 25012; r[n].low = m < 570 || m > 574 ? 24999 : 24985; r[n].tick_volume = 5;
         if(m < 570) r[n].high = 25001;
         if(m == 570) { r[n].high = 25200; r[n].low = 24800; }        // before the first tick: MT5 rebuilds later bars from the ticks
        }
      Add(k, s + 576 * 60, 25009, 25019); Add(k, s + 576 * 60 + 1, 25010, 25012); Add(k, s + 576 * 60 + 30, 25010, 25015);
      if(kind == 0) Add(k, s + 600 * 60, 24957, 24959);
      if(kind == 1) Add(k, s + 660 * 60, 25411, 25413);
      if(kind == 2) Add(k, s + 954 * 60, 25062, 25064);
      Add(k, s + 958 * 60, 25500, 25502);
     }
   Print("ticks ", CustomTicksReplace("US100", 0, LONG_MAX, k), " bars ", CustomRatesReplace("US100", 0, LONG_MAX, r), " err ", GetLastError());
  }
'@
Start-Process (Join-Path $t.Root 'metaeditor64.exe') -ArgumentList "/compile:`"$mq`"" -Wait
[IO.File]::WriteAllLines("$env:RUNNER_TEMP\sym.ini", [string[]]@('[StartUp]', 'Script=MakePast', 'Symbol=EURUSD', 'Period=M1', 'ShutdownTerminal=1'), [Text.Encoding]::Unicode)
$x = Start-Process $t.Exe -ArgumentList "/config:`"$env:RUNNER_TEMP\sym.ini`"" -PassThru
if (-not $x.WaitForExit(120000)) { Stop-Process -Id $x.Id -Force }
try {
    $script:Fake = @{ connected = 1; robots_account = 1; account_trading = 1; account = 'A'; balance = 10000 }; $script:Answers = @('N')
    Invoke-Start
    Check 'bot runs before' (Test-Bot $t) 'True'
    $ini = Join-Path $t.Data 'openingdrive_start.ini'; $before = (Get-FileHash $ini).Hash
    function Get-Ny { [DateTime]'2026-12-28 09:36' }                   # a Monday morning: must refuse and leave the bot alone
    $msg = ''; try { Invoke-Check 8 } catch { $msg = $_.Exception.Message }
    Check 'refuses during the trade' ($msg -like 'The bot needs MT5*') 'True'
    Check 'bot untouched' (Test-Bot $t) 'True'
    function Get-Ny { [DateTime]'2026-12-27 08:00' }
    $sw = [Diagnostics.Stopwatch]::StartNew(); Invoke-Check 8; Write-Host "took $([int]$sw.Elapsed.TotalSeconds) seconds"
    $f = Join-Path ([Environment]::GetFolderPath('Desktop')) 'PAST_PRICES.txt'
    Get-Content $f | ForEach-Object { Write-Host "   $_" }
    $rows = @(Get-Content $f | Where-Object { $_ -match '^\d{4}\.' -and $_.Split(',').Count -ge 15 } | ForEach-Object { , $_.Split(',') })
    Check 'clock found' ((Get-Content $f)[0] -like '*clock=7*') 'True'
    Check 'mornings replayed' $rows.Count 10
    Check 'stop mornings' (@($rows | Where-Object { "$($_[6]) $($_[7]) $($_[8]) $($_[9]) $($_[10]) $($_[11]) $($_[12]) $($_[13]) $($_[14])" -eq '2.00 5.00 1 50.00 25012.00 stop 10:00:00 3.00 -1.100' }).Count) 3
    Check 'target mornings' (@($rows | Where-Object { "$($_[11]) $($_[12]) $($_[14])" -eq 'target 11:00:00 7.960' }).Count) 3
    Check 'close mornings' (@($rows | Where-Object { "$($_[11]) $($_[14])" -eq 'close 1.000' }).Count) 4
    Check 'finished' ((Get-Content $f)[-1]) 'end=1'
    Check 'summary' "$((Get-Result $f).Days) $((Get-Result $f).Mid)" '10 2'
    Check 'bot is back' (Test-Bot $t) 'True'
    Check 'start file as before' ((Select-String -Path $ini -Pattern 'Expert=OpeningDriveScaled' -Encoding Unicode) -ne $null) 'True'
    Check 'one MT5' @(Get-Proc $t).Count 1
} catch { Write-Host "FAIL $($_.Exception.Message)  $($_.InvocationInfo.PositionMessage)"; $fail++ }
Get-ChildItem (Join-Path $t.Data 'logs\2*.log'), (Join-Path $t.Data 'MQL5\Logs\*.log') -ErrorAction SilentlyContinue | ForEach-Object { Write-Host "-- $($_.Name)"; Get-Content $_.FullName -Encoding Unicode | Select-Object -Last 40 | ForEach-Object { Write-Host "   $_" } }
if ($fail) { throw "$fail checks failed" }
Write-Host 'ALL OK'
