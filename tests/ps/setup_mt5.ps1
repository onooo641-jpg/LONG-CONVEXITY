# START.bat's work on a real MT5 without any login: a custom US100 stands in for the broker's symbol
$ErrorActionPreference = 'Stop'
$dir = $args[0]                                                        # the unpacked ZIP
$nf = Join-Path $dir 'night.ps1'                                       # this machine must not go to sleep
[IO.File]::WriteAllText($nf, [IO.File]::ReadAllText($nf).Replace('Add-Type -AssemblyName System.Windows.Forms', "return`r`n    Add-Type -AssemblyName System.Windows.Forms"))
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

# clean mornings only: bought challenges until the first payout
$all = 'fundingpips10k_challenge_budget154.set'; $few = 'fundingpips10k_challenge_until_first_payout.set'
Check 'set: trial' (Get-Set '1' 1 0).Set $all
Check 'set: bought' (Get-Set '1' 2 0).Set $few
Check 'set: reset' (Get-Set '1' 3 0).Set $few
Check 'set: after a payout' (Get-Set '1' 3 420).Set $all
Check 'set: funded' (Get-Set '2' 2 0).Set 'fundingpips10k_funded.set'
$messy = L '2026.12.30' 'skip' 'messy opening move (challenge)' '0.31'
Check 'messy morning' ((Get-Status @((L '2026.12.28' 'exit' 'stop' '1' '-140' '9860'), $messy) 10000).Say -like 'Nothing to do. The last morning was messy*') 'True'
Check 'messy morning after the target' ((Get-Status @((L '2026.12.28' 'exit' 'target' '1' '900' '11205'), $messy) 10000).Say -like 'TARGET REACHED*') 'True'
Check 'messy morning, not yet at the target' ((Get-Status @((L '2026.12.28' 'exit' 'target' '1' '900' '11190'), $messy) 10000).Say -like 'TARGET*') 'False'
Check 'messy morning, funded, high balance' ((Get-Status @((L '2026.12.28' 'exit' 'target' '1' '900' '11205'), (L '2026.12.30' 'skip' 'messy opening move' '0.31')) 10000).Say -like 'TARGET*') 'False'
Check 'messy morning keeps the payout message' ((Get-Status @((L '2026.12.28' 'skip' 'payout secured: paused'), (L '2026.12.30' 'skip' 'messy opening move' '0.31')) 10000).Say -like 'PAYOUT READY*') 'True'
$wrong = L '2026.12.30' 'skip' 'account size does not fit the settings' '10000.00' '100000.00'
Check 'wrong size: said' ((Get-Status @((L '2026.12.28' 'exit' 'stop' '1' '-1400' '98600'), $wrong) 100000).Say -like 'NO TRADE*Double-click START.') 'True'
Check 'night: wrong size means done' (Get-BotState @($wrong) ([DateTime]'2026-12-30 09:40')) 'done'
Check 'night: messy means done' (Get-BotState @($messy) ([DateTime]'2026-12-30 09:40')) 'done'

Check 'funded file: no payout' (Get-Funded 0 3) '2'
Check 'funded file: first payout' (Get-Funded 420 3) '3'
Check 'funded file: far ahead' (Get-Funded 470 3) '4'

# without anybody at the PC: what was booked, which settings, what to tell the owner
function Op($when, $usd, $after) { [pscustomobject]@{ When = $when; Usd = $usd; After = $after } }
$ops = @((Op '2027.02.01 08:00:00' 10000 10000), (Op '2027.02.20 08:00:00' -120 10380), (Op '2027.03.01 08:00:00' -520 10000))
Check 'payout found, news deduction not' (@(Get-NewPayouts $ops 10000 @()) -join ';') '2027-03-01,416.00,auto 2027.03.01 08:00:00'
Check 'payout counted once' @(Get-NewPayouts $ops 10000 @('2027-03-01,416.00,auto 2027.03.01 08:00:00')).Count 0
Check 'payout typed by hand' @(Get-NewPayouts $ops 10000 @('2027-03-05,416')).Count 0
Check 'older payout by hand' @(Get-NewPayouts $ops 10000 @('2027-02-15,300')).Count 1
function Au($stage, $n, $acct, $bal, $lines, $paid) { $r = Get-Auto @{ account = 'X'; stage = $stage; challenges = $n; size = '10000' } @{ account = $acct; balance = "$bal" } (Get-Status $lines 10000) $paid; "$($r.key) $($r.n) $($r.new) $([bool]$r.note)" }
$hit = L '2026.12.28' 'skip' 'challenge target reached: wait'; $dead = L '2026.12.28' 'exit' 'stop' '1' '-140' '9001'; $calm = L '2026.12.28' 'exit' 'stop' '1' '-140' '9860'
Check 'auto: nothing new' (Au '1' 2 'X' 9860 @($calm) 0) '1 2 False False'
Check 'auto: after the trial' (Au '1' 1 'Y' 10000 @($hit) 0) '1 2 True False'
Check 'auto: passed' (Au '1' 2 'Y' 10000 @($hit) 0) '2 2 True False'
Check 'auto: passed the same evening' (Au '1' 2 'Y' 10000 @((L '2026.12.28' 'exit' 'target' '1' '900' '11205')) 0) '2 2 True False'
Check 'auto: failed, new login' (Au '1' 2 'Y' 10000 @($dead) 0) '1 3 True False'
Check 'auto: reset, same login' (Au '1' 2 'X' 10000 @($dead) 0) '1 3 True False'
Check 'auto: funded failed, reset' (Au '3' 2 'X' 10000 @($dead) 300) '1 3 True False'
Check 'auto: unclear new login' (Au '1' 2 'Y' 10000 @($calm) 0) '1 2 False True'
Check 'auto: first payout' (Au '2' 2 'X' 10000 @($calm) 300) '3 2 False False'
Check 'auto: far ahead' (Au '3' 2 'X' 10000 @($calm) 385) '4 2 False False'
$now = [DateTime]'2027-06-01'; $far = [DateTime]'2027-12-24'
function Td($line, $n, $paid, $bought, $day = $now) { Get-Todo (Get-Status @($line) 10000) @{ challenges = $n; bought = $bought } $paid $day $far }
Check 'todo: trial failed' ((Td $dead 1 0 '') -like '*costs nothing*') 'True'
Check 'todo: first try failed' ((Td $dead 2 0 '2027-01-08') -like '*press Reset*') 'True'
Check 'todo: second try failed' ((Td $dead 3 0 '2027-01-08') -like '*STOP*') 'True'
Check 'todo: payouts left, choice of the next account' ((Td $dead 2 577 '2027-01-08') -like '*$500 ahead*NOT press Reset*$25K*') 'True'
Check 'todo: too little left for it' ((Td $dead 2 576 '2027-01-08') -like '*press Reset there*') 'True'
Check 'todo: far ahead after day 300' ((Td $dead 2 700 '2026-07-20') -like '*$623 ahead*$111*') 'True'
Check 'todo: some left after day 300' ((Td $dead 2 600 '2026-07-20') -like '*press Reset there*') 'True'
Check 'todo: rich, but year 1' ((Td $dead 2 4000 '2027-01-08') -like '*$3,923 ahead*$25K*') 'True'
Check 'todo: year 2' ((Td $dead 2 4000 '2026-05-01') -like '*$3,923 ahead*Audacity*$50K*') 'True'
Check 'todo: year 2, smallest' ((Td $dead 2 1833 '2026-05-01') -like '*$1,756 ahead*$25K*') 'True'
Check 'todo: year 2, not enough' ((Td $dead 2 1831 '2026-05-01') -like '*$1,754 ahead*$111*') 'True'
Check 'todo: year 2, largest' ((Td $dead 2 5019 '2026-05-01') -like '*$4,942 ahead*$100K*') 'True'
Check 'todo: calendar' ((Td $calm 2 0 '2027-01-08' ([DateTime]'2027-12-05')) -like '*calendar*') 'True'
Check 'todo: nothing' (Td $calm 2 0 '2027-01-08') 'Nothing to do. Leave MT5 open.'

# what to click after passing, and the day to ask for a payout
$quiet = 'Nothing to do. Leave MT5 open.'
function Pt($stage, $n, $bal, $ops, $lines, $day, $acct = 'X') {
    $old = @{ account = 'X'; stage = $stage; challenges = $n; size = '10000'; bought = '2027-01-08' }
    $m = Get-Todo (Get-Status $lines 10000) $old 0 ([DateTime]$day) $far (Get-PayInfo @{ account = $acct; balance = "$bal"; ops = @($ops) } $old $lines)
    if ($m.Length -gt 245) { Write-Host "FAIL message too long ($($m.Length)): $m"; $script:fail++ }
    $m
}
$won = L '2027.04.30' 'exit' 'target' '1' '900' '11205'; $in0 = L '2027.04.30' 'entry' 'ok' '10009'                          # the challenge before
$in = L '2027.05.04' 'entry' 'ok' '10009'; $up = L '2027.05.04' 'exit' 'time' '1' '250' '10250'; $no = L '2027.05.18' 'entry' 'FAILED' '10017'
$wait = L '2027.05.12' 'skip' 'payout secured: paused until it is paid'; $dep = Op '2027.05.03 10:00:00' 10000 10000; $out = Op '2027.05.20 10:00:00' -250 10000
Check 'passed: said right after the trade' ((Pt '1' 2 11205 @((Op '2027.02.01 08:00:00' 10000 10000)) @($in0, $won) '2027-05-01') -like 'TARGET REACHED*Set Reward Cycle: Bi-Weekly 80%*') 'True'
Check 'passed: the free trial' ((Pt '1' 1 11205 @((Op '2027.02.01 08:00:00' 10000 10000)) @($in0, $won) '2027-05-01') -like 'The free trial reached*') 'True'
Check 'not passed yet' (Pt '1' 2 11190 @((Op '2027.02.01 08:00:00' 10000 10000)) @($in0, (L '2027.04.30' 'exit' 'target' '1' '900' '11190')) '2027-05-01') $quiet
Check 'payout: day 13' (Pt '2' 2 10250 @($dep) @($in0, $in, $up) '2027-05-17') $quiet
Check 'payout: day 14' ((Pt '2' 2 10250 @($dep) @($in0, $in, $up) '2027-05-18') -like 'PAYOUT DAY*Request Reward*about $250)*Already asked?*') 'True'
Check 'payout: less than 1%' (Pt '2' 2 10099 @($dep) @($in0, $in, $up) '2027-05-18') $quiet
Check 'payout: the bot waits' ((Pt '2' 2 11340 @($dep) @($in0, $in, $up, $wait) '2027-05-12') -like 'PAYOUT SAFE*18 May*') 'True'
Check 'payout: the bot waits, day 14' ((Pt '2' 2 11340 @($dep) @($in0, $in, $up, $wait) '2027-05-18') -like 'PAYOUT DAY*about $1,340)*') 'True'
Check 'payout: first trade not known' ((Pt '2' 2 11340 @($dep) @($wait) '2027-05-18') -like 'PAYOUT READY*') 'True'
Check 'payout: other account in MT5' ((Pt '2' 2 11340 @($dep) @($in, $wait) '2027-05-18' 'Y') -like 'PAYOUT READY*') 'True'
Check 'payout: the second one, day 13' (Pt '3' 2 10250 @($dep, $out) @($in, $up) '2027-06-02') $quiet
Check 'payout: the second one, day 14' ((Pt '3' 2 10250 @($dep, $out) @($in, $up) '2027-06-03') -like 'PAYOUT DAY*about $250)*') 'True'
Check 'refused while it is processed' ((Pt '2' 2 10250 @($dep) @($in, $up, $no) '2027-05-19') -like 'PAYOUT DAY*refused order is normal then.') 'True'
Check 'refused before it was paid' (Pt '3' 2 10000 @($dep, $out) @($in, $up, $no) '2027-05-21') $quiet
Check 'refused, no payout asked' ((Pt '2' 2 9860 @($dep) @($in, $up, $no) '2027-05-19') -like 'PROBLEM*') 'True'
Check 'refused after it was paid' ((Pt '3' 2 10000 @($dep, $out) @($in, $up, (L '2027.05.24' 'entry' 'FAILED' '10019')) '2027-05-25') -like 'PROBLEM*') 'True'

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
# is the clean-mornings rule in the settings the bot was really started with?
function Few { [bool]((Get-Content (Join-Path $t.Data 'MQL5\Presets\openingdrive_now.set') -Raw -Encoding Unicode) -match '(?m)^InpChalMessy=0/0/0/0') }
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
    Check 'trial takes every morning' (Few) 'False'
    $want = 2; Go 'clicked again, nothing new' @{ account = 'A'; balance = 10120 } @() '1' 'risk 1.40 challenge' 1
    $want = 1; Go 'bought account' @{ account = 'B'; balance = 10000 } @('N') '1' 'risk 1.40 challenge' 2
    Check 'bought account: clean mornings only' "$(Few) $((Get-Stage $t)['settings'])" "True $few"
    Add-Content $jf '2026.12.20 15:00:00,2026.12.20 10:00:00,x,exit,stop,1,-140.00,9010.00,9010.00,,,,,,'
    Check 'failed is shown' ((Get-Status @(Read-Journals) 10000).Say -like '*FAILED*') 'True'
    Go 'reset, same login' @{ account = 'B'; balance = 10000 } @() '1' 'risk 1.40 challenge' 3
    Check 'reset: clean mornings only' (Few) 'True'
    Go 'passed' @{ account = 'C'; balance = 10000 } @('Y') '2' 'risk 1.40 funded' 3
    $want = 2; Go 'funded, no payout yet' @{ account = 'C'; balance = 10200 } @('N') '2' 'risk 1.40 funded' 3
    $want = 1; Go 'first payout' @{ account = 'C'; balance = 10000 } @('Y', 'abc', '$250') '3' 'risk 1.10 funded' 3
    Check 'funded: not the challenge rule' (Few) 'False'
    Go 'second payout, ahead' @{ account = 'C'; balance = 10000 } @('Y', '300') '4' 'risk 1.55 funded' 3
    # the same without anybody at the PC: the bot's account file is written by hand here, because there is no login
    $pay = Join-Path $files 'opening_drive_payouts.csv'
    function Auto($n, $acct, $bal, $ops, $stage, $risk, $challenges, $says) {
        Write-Host "== auto: $n"
        $u = [DateTime]::UtcNow
        [IO.File]::WriteAllLines((Join-Path $files 'opening_drive_account.txt'), [string[]](@("written=$($u.ToString('yyyy.MM.dd HH:mm:ss'))", "account=$acct", "balance=$bal", 'open_positions=0', 'phone=0', 'complete=1') + $ops + @('end=1')))
        $x = Invoke-Auto $t $u.AddMinutes(-1) $true; $g = Get-Stage $t
        Check "auto $n stage" "$($g['stage']) $($g['challenges']) $($g['account'])" "$stage $challenges $acct"
        Check "auto $n settings" ((@(Starts)[-1]) -match [regex]::Escape($risk)) 'True'
        Check "auto $n running" (Test-Bot $t) 'True'
        Check "auto $n says ($x)" ($x -like $says) 'True'
    }
    Add-Content $jf '2026.12.20 15:00:00,2026.12.20 10:00:00,x,exit,stop,1,-140.00,8790.00,8790.00,,,,,,'
    Auto 'funded failed and reset' 'C' '10000.00' @() '1' 'risk 1.40 challenge' 4 'Settings changed*'
    Check 'reset after a payout: every morning again' "$(Few) $((Get-Stage $t)['settings'])" "False $all"
    Remove-Item $pay
    Add-Content $jf '2026.12.20 15:00:00,2026.12.20 10:00:00,x,skip,challenge target reached: wait for the funded account,,,,,,,,,,'
    Auto 'passed' 'D' '10000.00' @('op=2027.02.01 08:00:00,10000.00,10000.00') '2' 'risk 1.40 funded' 4 '*If that is wrong*'
    Auto 'news deduction' 'D' '10200.00' @('op=2027.02.01 08:00:00,10000.00,10000.00', 'op=2027.02.09 08:00:00,-120.00,10200.00') '2' 'risk 1.40 funded' 4 ''
    Auto 'payout' 'D' '10000.00' @('op=2027.02.01 08:00:00,10000.00,10000.00', 'op=2027.03.01 08:00:00,-520.00,10000.00') '3' 'risk 1.10 funded' 4 'PAYOUT of about $416.00*'
    Auto 'same payout again' 'D' '10000.00' @('op=2027.02.01 08:00:00,10000.00,10000.00', 'op=2027.03.01 08:00:00,-520.00,10000.00') '3' 'risk 1.10 funded' 4 ''
    Check 'stale account file ignored' (Invoke-Auto $t ([DateTime]::UtcNow.AddMinutes(5)) $true) ''
    # the whole nightly step, as the wake-up task calls it: second payout, $308 ahead (416 + 200 - 3 x 77 = 385)
    $u = [DateTime]::UtcNow
    [IO.File]::WriteAllLines((Join-Path $files 'opening_drive_account.txt'), [string[]]@("written=$($u.ToString('yyyy.MM.dd HH:mm:ss'))", 'account=D', 'balance=10000.00', 'open_positions=0', 'phone=0', 'complete=1', 'op=2027.02.01 08:00:00,10000.00,10000.00', 'op=2027.03.01 08:00:00,-520.00,10000.00', 'op=2027.03.15 08:00:00,-250.00,10000.00', 'end=1'))
    $x = @(Update-Bot $u.AddMinutes(-1) 0 $true)[-1]; $g = Get-Stage $t
    Check "nightly step ($x)" ($x -like 'PAYOUT of about $200.00*' -and $g['stage'] -eq '4' -and (Test-Bot $t)) 'True'
    Check 'nightly step settings' ((@(Starts)[-1]) -match 'risk 1\.55 funded') 'True'
    Write-Status 'PAYOUT of about $416.00 seen.'
    Check 'phone message' (Get-Content (Join-Path $files 'opening_drive_say.txt')) 'PAYOUT of about $416.00 seen.'
    Remove-Item (Join-Path $files 'opening_drive_say.txt'); Write-Status 'PAYOUT of about $416.00 seen.'
    Check 'phone message not repeated' (Test-Path (Join-Path $files 'opening_drive_say.txt')) 'False'
    # the evening message, tonight's result, and START shortly before the trade (the bot's account file is again written by hand)
    $say = Join-Path $files 'opening_drive_say.txt'; $acc = Join-Path $files 'opening_drive_account.txt'; $keep = [IO.File]::ReadAllText($acc)
    function Acc($acct, $min) { [IO.File]::WriteAllLines($acc, [string[]]@("written=$([DateTime]::UtcNow.AddMinutes($min).ToString('yyyy.MM.dd HH:mm:ss'))", "account=$acct", 'balance=10000.00', 'open_positions=0', 'phone=0', 'complete=1', 'end=1')) }
    function Wait-Night { for ($i = 0; $i -lt 25 -and (Get-ScheduledTask OpeningDriveNight).State -eq 'Running'; $i++) { Start-Sleep 1 }; Stop-ScheduledTask OpeningDriveNight -ErrorAction SilentlyContinue }
    $n0 = Get-Ny; Acc 'D' 5; Send-Ready ([DateTime]::UtcNow) ($n0.Hour * 60 + $n0.Minute + 1)
    Check "ready message ($(Get-Content $say))" ((Get-Content $say) -match '^Ready\. Trade at \d{1,2}:36[ap]m if the US market is open\.$') 'True'
    Remove-Item $say; Acc 'D' -10; Send-Ready ([DateTime]::UtcNow) 0
    Check 'no ready message when MT5 is not connected' (Test-Path $say) 'False'
    Write-Status '' 'Trade closed (stop): -140.21. Balance 9859.79.'
    Check 'result on the phone' (Get-Content $say) 'Trade closed (stop): -140.21. Balance 9859.79.'
    Check 'status file: phone messages off' ((Get-Content (Join-Path ([Environment]::GetFolderPath('Desktop')) 'BOT STATUS.txt') -Raw) -match 'Phone messages are OFF') 'True'
    $b = @(Starts).Count; Acc 'D' 5
    Check 'START before the trade, same login: left alone' "$(Resume-Evening $t 'D' 8) $(@(Starts).Count - $b)" 'True 0'
    Wait-Night; Check 'START also starts the wake-up task' ((Get-Content (Join-Path $dir 'night_log.txt') -Tail 3) -join '|' -match 'New York') 'True'
    Close-Terminal $t; Acc 'D' 5
    Check 'START before the trade, MT5 was closed: bot is back' "$(Resume-Evening $t 'D' 8) $(@(Starts).Count - $b) $(Test-Bot $t)" 'True 1 True'
    Wait-Night
    Acc 'E' 5; Check 'START before the trade, other login: full setup' (Resume-Evening $t 'D' 8) 'False'
    Acc 'D' -10; Check 'START before the trade, not connected: full setup' (Resume-Evening $t 'D' 8) 'False'
    [IO.File]::WriteAllText($acc, $keep); Remove-Item $say
    $want = 3; Go 'START after the bot did it alone' @{ account = 'D'; balance = 10000 } @('Y', 'N') '4' 'risk 1.55 funded' 4
    # MT5 closed or restarted without the bot: the nightly check brings back exactly one
    Close-Terminal $t; $b = @(Starts).Count
    Start-Process $t.Exe; Start-Sleep 15
    Check 'nightly check' (Repair-Bot $t 30) 'restarted'
    Start-Sleep 10; Check 'exactly one came back' (@(Starts).Count - $b) 1
    Check 'one chart' @(Charts).Count 1
    # START while a trade is open: nothing changes, and after a shutdown the bot comes back with the same settings
    $was = (Get-Stage $t)['settings']; $b = @(Starts).Count
    Resume-Open $t; Check 'open trade, bot running: left alone' (@(Starts).Count - $b) 0
    Close-Terminal $t; Resume-Open $t
    Check 'open trade after a shutdown: bot is back' "$(Test-Bot $t) $(@(Starts).Count - $b) $((Get-Stage $t)['settings'] -eq $was)" 'True 1 True'
    Check 'wake-up set' ([bool](Get-ScheduledTask OpeningDriveNight -ErrorAction SilentlyContinue)) 'True'
    Write-Status
    $desk = [Environment]::GetFolderPath('Desktop'); $r = Get-Content (Join-Path $desk 'FOR_CLAUDE.txt') -Raw
    Check 'report' ($r -match 'contract_size=20.00' -and $r -match ',start,' -and $r -notmatch '(?m)^account=') 'True'
    Check 'status file' (Test-Path (Join-Path $desk 'BOT STATUS.txt')) 'True'
} catch { Write-Host "FAIL $($_.Exception.Message)  $($_.InvocationInfo.PositionMessage)"; $fail++ }
Get-ChildItem (Join-Path $t.Data 'logs\2*.log'), (Join-Path $t.Data 'MQL5\Logs\*.log') -ErrorAction SilentlyContinue | ForEach-Object { Write-Host "-- $($_.Name)"; Get-Content $_.FullName -Encoding Unicode | Select-String -Pattern 'Experts|config|set file|exit|rror' | Select-Object -Last 40 | ForEach-Object { Write-Host "   $_" } }
if ($fail) { throw "$fail checks failed" }
Write-Host 'ALL OK'
