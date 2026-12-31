$ErrorActionPreference = 'Stop'
$dir = Join-Path $PSScriptRoot '..\..\00_JX_START_HERE\auto_pc'
. (Join-Path $dir 'night.ps1')
$fail = 0
function Check($n, $got, $want) { if ("$got" -ne "$want") { Write-Host "FAIL $n : got $got, want $want"; $script:fail++ } else { Write-Host "ok   $n" } }
$ny = [DateTime]'2026-12-28 10:00'
$h = 'utc,ny,program,event,a,b,c,d,e,f,g,h,i,j'
function L($day, $who, $ev, $a) { "$day 14:35:01,$day 09:35:01,$who,$ev,$a,,,,,,,,," }
$d = '2026.12.28'; $y = '2026.12.24'; $old = '2026.12.01'
Check 'empty' (Get-BotState @($h) $ny) 'waiting'
Check 'only yesterday' (Get-BotState @($h, (L $y 'A' 'exit' 'stop')) $ny) 'waiting'
Check 'signal only' (Get-BotState @((L $d 'A' 'start' ''), (L $d 'A' 'signal' '')) $ny) 'waiting'
Check 'entry' (Get-BotState @((L $d 'A' 'entry' 'ok')) $ny) 'open'
Check 'entry then exit' (Get-BotState @((L $d 'A' 'entry' 'ok'), (L $d 'A' 'exit' 'stop')) $ny) 'done'
Check 'entry then flat failed' (Get-BotState @((L $d 'A' 'entry' 'ok'), (L $d 'A' 'flat' '15:55 flat')) $ny) 'open'
Check 'entry then restart' (Get-BotState @((L $d 'A' 'entry' 'ok'), (L $d 'A' 'start' ''), (L $d 'A' 'skip' 'late')) $ny) 'open'
Check 'skip' (Get-BotState @((L $d 'A' 'skip' 'spread')) $ny) 'done'
Check 'entry failed' (Get-BotState @((L $d 'A' 'entry' 'FAILED')) $ny) 'done'
Check 'paper' (Get-BotState @((L $d 'A' 'paper' 'trading disabled')) $ny) 'done'
Check 'two accounts, one open' (Get-BotState @((L $d 'A' 'entry' 'ok'), (L $d 'B' 'skip' 'x')) $ny) 'open'
Check 'two accounts, one silent' (Get-BotState @((L $y 'B' 'exit' 'stop'), (L $d 'A' 'skip' 'x')) $ny) 'waiting'
Check 'old account ignored' (Get-BotState @((L $old 'B' 'exit' 'stop'), (L $d 'A' 'skip' 'x')) $ny) 'done'
Check 'stay while open' (Get-Action 'open' 900) 'stay'
Check 'open too late' (Get-Action 'open' 980) 'warn-open'
Check 'sleep when done' (Get-Action 'done' 590) 'sleep'
Check 'wait early' (Get-Action 'waiting' 590) 'stay'
Check 'nothing by ten' (Get-Action 'waiting' 600) 'warn-nothing'
$end = "$d 14:47:10,$d 09:47:10,A,exit,stop,28131.30,-140.21,9859.79,,,,,,"
Check 'phone: result' (Get-Result @((L $d 'A' 'entry' 'ok'), $end) $ny) 'Trade closed (stop): -140.21. Balance 9859.79.'
Check 'phone: a winner, closed by time' (Get-Result @("$d 20:56:01,$d 15:56:01,A,exit,flat/other,27500.10,812.40,10812.40,,,,,,") $ny) 'Trade closed (end of the day): +812.40. Balance 10812.40.'
Check 'phone: no trade' (Get-Result @((L $d 'A' 'skip' 'messy opening move (challenge)')) $ny) 'No trade tonight: messy opening move (challenge).'
Check 'phone: a skip after the trade is not the result' (Get-Result @($end, (L $d 'A' 'skip' 'late')) $ny) 'Trade closed (stop): -140.21. Balance 9859.79.'
Check 'phone: nothing from yesterday' (Get-Result @((L $y 'A' 'exit' 'stop')) $ny) ''

# native calls, journal search and the scheduled task on this machine
Add-Native; Set-Awake $true; Set-Awake $false
Check 'idle time readable' ([W.N]::IdleMinutes() -ge 0) 'True'
$t = "$env:APPDATA\MetaQuotes\Terminal\TESTID\MQL5\Files"; New-Item -ItemType Directory -Force $t | Out-Null
Set-Content "$t\opening_drive_journal.csv" @($h, (L $d 'A' 'entry' 'ok'))
$lock = New-Object IO.FileStream("$t\opening_drive_journal.csv", 'Open', 'ReadWrite', 'Read')      # as MT5 holds it while writing
Check 'journal read while open' (Get-BotState @(Read-Journals) $ny) 'open'
$lock.Close()
powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $dir 'install.ps1')
$k = Get-ScheduledTask OpeningDriveNight
Check 'wakes the PC' $k.Settings.WakeToRun 'True'
Check 'two triggers in each of the two hours' $k.Triggers.Count 4
Check 'ten minutes apart' ((@($k.Triggers | ForEach-Object { ([DateTime]$_.StartBoundary).ToUniversalTime().ToString('HH:mm') }) | Sort-Object) -join ' ') '13:12 13:22 14:12 14:22'
Check 'weekdays' (($k.Triggers | ForEach-Object { $_.DaysOfWeek }) -join ',') '62,62,62,62'
Start-ScheduledTask OpeningDriveNight; Start-Sleep 25
$log = Get-Content (Join-Path $dir 'night_log.txt') -ErrorAction SilentlyContinue
Write-Host "log: $log"; Check 'task ran the script' ([bool]($log -match 'New York')) 'True'
Stop-ScheduledTask OpeningDriveNight -ErrorAction SilentlyContinue
powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $dir 'install.ps1') -Remove
Check 'removed' ([bool](Get-ScheduledTask OpeningDriveNight -ErrorAction SilentlyContinue)) 'False'
if ($fail) { throw "$fail checks failed" }
Write-Host 'ALL OK'
