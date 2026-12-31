# START.bat opens this. No menu: it looks at MT5, works out what to do, does it, and asks a yes/no question only when it cannot know.
# It never trades and never asks for a password.
param([string]$Terminal = '', [switch]$Offline)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'night.ps1')
$Answers = $null                                             # the test fills these in instead of a person
$Fake = $null

$Sets = @{
    '1' = @{ Name = 'challenge or free trial';                    Set = 'fundingpips10k_challenge_budget154.set' }
    '1c' = @{ Name = 'challenge, clean mornings only until the first payout'; Set = 'fundingpips10k_challenge_until_first_payout.set' }
    '2' = @{ Name = 'funded, before the first payout';            Set = 'fundingpips10k_funded.set' }
    '3' = @{ Name = 'funded, after the first payout';             Set = 'fundingpips10k_funded_after_first_payout.set' }
    '4' = @{ Name = 'funded, payouts well above the fees';        Set = 'fundingpips10k_funded_once_300_ahead.set' }
}
$Inv = [Globalization.CultureInfo]::InvariantCulture
# a message for the phone may have 245 characters
$Reached = 'TARGET REACHED. FundingPips dashboard: ID check if still open, sign the agreement they email you, then at status New click Set Reward Cycle: Bi-Weekly 80%. Without that click it cannot trade. Log in to the new account in MT5 the same day.'
$PhoneOff = 'Phone messages are OFF. Switch them on once: MT5 > Tools > Options > Notifications (steps in the setup page). Then no message in the evening tells you that something is wrong.'
# the settings of a stage. A bought challenge trades clean mornings only until the first payout has come (the owner's choice, 29 Dec 2026).
function Get-Set([string]$Key, [int]$Challenges, [double]$Paid) { if ($Key -eq '1' -and $Challenges -ge 2 -and $Paid -le 0) { return $Sets['1c'] }; return $Sets[$Key] }

function Read-Answer([string]$q) {
    if ($null -ne $script:Answers) { $a, $script:Answers = $script:Answers; $script:Answers = @($script:Answers); Write-Host "$q -> $a"; return "$a" }
    return Read-Host $q
}
function Ask-Yes([string]$q) { while ($true) { $a = (Read-Answer "$q (Y/N)").Trim().ToUpper(); if ($a -in 'Y', 'YES') { return $true }; if ($a -in 'N', 'NO') { return $false } } }

# files: next to this script (the ZIP) or in the repo
function Get-Src([string]$Name) {
    foreach ($d in $PSScriptRoot, (Join-Path $PSScriptRoot '..\presets'), (Join-Path $PSScriptRoot '..\..\mt5')) {
        $p = Join-Path $d $Name
        if (Test-Path $p) { return (Resolve-Path $p).Path }
    }
    throw "File missing: $Name. Unpack the whole ZIP first, then start START.bat from the unpacked folder."
}

# the settings text with the account size of this account
function Convert-Set([string]$Text, [double]$Size) { [regex]::Replace($Text, '(?m)^InpAccountSize=[^\r\n]*', "InpAccountSize=$($Size.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture))") }
function Get-Size([double]$Balance) {
    foreach ($s in 5000, 10000, 25000, 50000, 100000, 200000) { if ([Math]::Abs($Balance / $s - 1) -le 0.13) { return [double]$s } }
    return 0.0
}

function Read-Probe([string]$Path) {
    $h = @{}
    foreach ($l in Get-Content $Path) { $k, $v = $l -split '=', 2; if ($k) { $h[$k] = $v } }
    return $h
}
function Invoke-Probe($T) {
    $f = Join-Path $T.Data 'MQL5\Files\pc_probe.txt'
    foreach ($sym in 'EURUSD', 'NDX100', 'US100', 'NAS100') {
        if (Test-Path $f) { Remove-Item $f }
        Start-Robot $T 'PcProbe' $sym ''
        for ($i = 0; $i -lt 60 -and -not (Test-Path $f); $i++) { Start-Sleep -Seconds 2 }
        if (Test-Path $f) {
            for ($i = 0; $i -lt 20 -and (Get-Proc $T).Count; $i++) { Start-Sleep -Seconds 1 }
            Close-Terminal $T
            return Read-Probe $f
        }
        Close-Terminal $T
    }
    throw 'MT5 did not answer.'
}

function Install-Files($T) {
    $m = Join-Path $T.Data 'MQL5'
    foreach ($d in 'Experts', 'Files', 'Presets') { New-Item -ItemType Directory -Force (Join-Path $m $d) | Out-Null }
    Copy-Item (Get-Src 'early_close_2026_27.csv') (Join-Path $m 'Files') -Force
    foreach ($n in 'OpeningDriveScaled', 'PcProbe') {
        $mq = Join-Path $m "Experts\$n.mq5"; $ex = Join-Path $m "Experts\$n.ex5"
        Copy-Item (Get-Src "$n.mq5") $mq -Force
        if (Test-Path $ex) { Remove-Item $ex }
        Start-Process (Join-Path $T.Root 'metaeditor64.exe') -ArgumentList "/compile:`"$mq`"" -Wait
        for ($i = 0; $i -lt 30 -and -not (Test-Path $ex); $i++) { Start-Sleep -Seconds 1 }
        if (-not (Test-Path $ex)) { throw "The bot could not be built ($n)." }
    }
}

# what the log says about the account, in plain words
function Get-Status([string[]]$Lines, [double]$Size) {
    $n = 0; $sum = 0.0; $bal = 0.0; $last = ''; $no = ''; $say = 'Nothing to do. Leave MT5 open.'
    foreach ($l in $Lines) {
        $f = $l.Split(',')
        if ($f.Count -lt 8 -or $f[1] -notmatch '^\d{4}\.') { continue }
        if ($f[3] -eq 'exit') {
            $n++; $p = 0.0; $b = 0.0; $inv = [Globalization.CultureInfo]::InvariantCulture
            [void][double]::TryParse($f[6], 'Any', $inv, [ref]$p); [void][double]::TryParse($f[7], 'Any', $inv, [ref]$b)
            $sum += $p; $bal = $b; $last = "$($f[1].Substring(0,10)) $($f[4]) $($p.ToString('+0.00;-0.00', $inv))"
            $say = 'Nothing to do. Leave MT5 open.'
        }
        if ($f[3] -eq 'skip' -and $f[4] -like 'challenge target reached*') { $say = $Reached }
        if ($f[3] -eq 'skip' -and $f[4] -like 'messy opening move*') {
            # on such a morning the bot stops before it looks at the target
            if ($f[4] -like '*(challenge)*' -and $Size -gt 0 -and $bal -ge $Size * 1.12 - 0.005) { $say = $Reached }
            elseif ($say -like 'Nothing*') { $say = 'Nothing to do. The last morning was messy, so the bot did not trade. That is normal. Leave MT5 open.' }
        }
        if ($f[3] -eq 'skip' -and $f[4] -like 'account size does not fit*') { $say = 'NO TRADE: the bot still has the settings of another account size. Double-click START.' }
        if ($f[3] -eq 'skip' -and $f[4] -like 'payout secured*') { $say = 'PAYOUT READY. Request it on the FundingPips dashboard as soon as it lets you. The bot notices by itself when it is paid.' }
        if ($f[3] -eq 'entry' -and $f[4] -eq 'FAILED') { $no = $f[1]; $say = 'PROBLEM: an order was refused. Send Claude FOR_CLAUDE.txt from the desktop.' }
    }
    if ($bal -gt 0 -and $Size -gt 0 -and $bal -le $Size * 0.905) { $say = 'The account has probably FAILED. Check the FundingPips dashboard and tell Claude before you pay again.' }
    return [pscustomobject]@{ Trades = $n; Sum = $sum; Balance = $bal; Last = $last; Say = $say; Refused = $no }
}
function Get-AllLines { @(foreach ($j in Find-Journals) { foreach ($o in @(Get-ChildItem (Join-Path $j.DirectoryName 'opening_drive_journal_*.csv') -ErrorAction SilentlyContinue)) { Get-Content $o.FullName } }) + @(Read-Journals) }

function Read-Pairs([string]$Path) { $h = @{}; if (Test-Path $Path) { foreach ($l in Get-Content $Path) { $k, $v = $l -split '=', 2; if ($k) { $h[$k] = $v } } }; return $h }
function Get-Stage($T) { Read-Pairs (Join-Path $T.Data 'MQL5\Files\opening_drive_stage.txt') }
function Get-Payouts($T) {
    $f = Join-Path $T.Data 'MQL5\Files\opening_drive_payouts.csv'; $sum = 0.0
    if (Test-Path $f) { foreach ($l in Get-Content $f) { $sum += [double]::Parse(($l -split ',')[1], $Inv) } }
    return $sum
}
# which funded file: 4 once payouts are $308 above the fees, 3 after any payout, otherwise 2. The first account is the free trial.
function Get-Funded([double]$Paid, [int]$Challenges) {
    if ($Paid -le 0) { return '2' }
    if ($Paid - 77 * [Math]::Max(1, $Challenges - 1) -ge 308) { return '4' }
    return '3'
}

# what the bot wrote about the account in the last minutes: balance and bookings (deposit, payout, reset). Nothing = not known.
function Read-Account($T) {
    $f = Join-Path $T.Data 'MQL5\Files\opening_drive_account.txt'
    if (-not (Test-Path $f)) { return $null }
    $h = @{ ops = @() }
    foreach ($l in Get-Content $f) {
        $k, $v = $l -split '=', 2
        if ($k -eq 'op') { $x = $v -split ','; $h.ops += [pscustomobject]@{ When = $x[0]; Usd = [double]::Parse($x[1], $Inv); After = [double]::Parse($x[2], $Inv) } } elseif ($k) { $h[$k] = $v }
    }
    if ($h['end'] -ne '1' -or $h['complete'] -ne '1') { return $null }
    return $h
}
# payouts booked on the funded account: at least 0.9% goes out and the starting balance is left (a news deduction leaves something else).
# FundingPips takes the whole profit and pays 80%. Returns the lines to add to the payouts file.
function Get-NewPayouts($Ops, [double]$Size, [string[]]$Have) {
    foreach ($o in $Ops) {
        if ($o.Usd -gt -0.009 * $Size -or [Math]::Abs($o.After / $Size - 1) -gt 0.01) { continue }
        $day = [DateTime]::ParseExact($o.When.Substring(0, 10), 'yyyy.MM.dd', $Inv); $known = $false
        foreach ($l in $Have) {
            $c = $l -split ','
            if ($c.Count -gt 2 -and $c[2] -eq "auto $($o.When)") { $known = $true }
            if ($c.Count -eq 2) { $d = ([DateTime]::ParseExact($c[0], 'yyyy-MM-dd', $Inv) - $day).TotalDays; if ($d -ge 0 -and $d -le 21) { $known = $true } }      # typed in by hand
        }
        if (-not $known) { "$($day.ToString('yyyy-MM-dd')),$((-0.8 * $o.Usd).ToString('0.00', $Inv)),auto $($o.When)" }
    }
}
# the balance now, and the day from which a payout can be asked for: 14 days after the first trade, later 14 days after the last payout was booked.
# Times are New York times (the server is 7 hours ahead). $null = not known. The date on the FundingPips dashboard is what counts.
function Get-PayInfo($A, $Old, [string[]]$Lines) {
    if ($null -eq $A -or -not $Old['size'] -or $A['account'] -ne $Old['account'] -or -not @($A.ops).Count) { return $null }
    $size = [double]::Parse($Old['size'], $Inv); $paid = @(Get-NewPayouts $A.ops $size @()); $fmt = 'yyyy.MM.dd HH:mm:ss'
    $when = if ($paid.Count) { ($paid[-1] -split ',auto ')[1] } else { @($A.ops)[0].When }
    $since = [DateTime]::ParseExact($when, $fmt, $Inv).AddHours(-7); $day = $null
    if ($paid.Count) { $day = $since.Date.AddDays(14) } else {
        foreach ($l in $Lines) {
            $f = $l.Split(',')
            if ($f.Count -lt 5 -or $f[1] -notmatch '^\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d$') { continue }
            if (-not (($f[3] -eq 'entry' -and $f[4] -eq 'ok') -or ($f[3] -eq 'limit' -and $f[4] -like 'filled*'))) { continue }
            $x = [DateTime]::ParseExact($f[1], $fmt, $Inv)
            if ($x -ge $since -and ($null -eq $day -or $x.Date.AddDays(14) -lt $day)) { $day = $x.Date.AddDays(14) }
        }
    }
    return @{ Balance = [double]::Parse($A['balance'], $Inv); Day = $day; Paid = [bool]$paid.Count; Since = $since.ToString($fmt, $Inv) }
}
# which settings the account needs now, without asking. note = it cannot know.
function Get-Auto($Old, $A, $St, [double]$Paid) {
    $size = [double]::Parse($Old['size'], $Inv); $bal = [double]::Parse($A['balance'], $Inv); $n = [int]$Old['challenges']; $key = $Old['stage']
    $r = @{ key = $key; n = $n; size = $size; new = $false; guess = $Old['guess']; note = '' }
    $failed = $St.Balance -gt 0 -and $St.Balance -le $size * 0.905
    if ($A['account'] -ne $Old['account']) {
        $z = Get-Size $bal
        $passed = $key -eq '1' -and ($St.Say -like 'TARGET REACHED*' -or $St.Balance -ge $size * 1.119)
        if ($z -eq 0) { $r.note = 'NEW ACCOUNT with an unusual balance. Double-click START.'; return $r }
        if ($n -le 1) { $r.key = '1'; $r.n = $n + 1 }                                          # after the free trial comes the bought challenge
        elseif ($passed) { $r.key = Get-Funded $Paid $n }
        elseif ($failed) { $r.key = '1'; $r.n = $n + 1 }
        else { $r.note = 'NEW ACCOUNT. Double-click START once, so that the bot gets the right settings.'; return $r }
        $r.size = $z; $r.new = $true; $r.guess = '1'
    } elseif ($failed -and [Math]::Abs($bal / $size - 1) -lt 0.005) { $r.key = '1'; $r.n = $n + 1; $r.new = $true }      # reset, same login
    elseif ($key -ne '1') { $r.key = Get-Funded $Paid $n }
    return $r
}
function Write-Stage($T, $P, [string]$Key, [double]$Size, [int]$N, $Old, [bool]$NewLog, [string]$Guess) {
    $b = $Old['bought']; if (-not $b -and $N -ge 2) { $b = Get-Date -Format 'yyyy-MM-dd' }
    [IO.File]::WriteAllLines((Join-Path $T.Data 'MQL5\Files\opening_drive_stage.txt'), [string[]]@("account=$($P['account'])", "stage=$Key", "settings=$((Get-Set $Key $N (Get-Payouts $T)).Set)", "size=$($Size.ToString($Inv))", "challenges=$N", "since=$(if ($NewLog) { Get-Date -Format 'yyyy-MM-dd HH:mm' } else { $Old['since'] })", "bought=$b", "guess=$Guess"))
}
# every night, before the open and after the trade: counts payouts and changes the settings without anybody at the PC
function Invoke-Auto($T, [DateTime]$SinceUtc, [bool]$MayRestart) {
    $old = Get-Stage $T; $a = Read-Account $T
    if (-not $old.Count -or -not $old['size'] -or $null -eq $a) { return '' }
    if ([DateTime]::ParseExact($a['written'], 'yyyy.MM.dd HH:mm:ss', $Inv) -lt $SinceUtc) { return '' }
    $size = [double]::Parse($old['size'], $Inv); $did = ''
    if ($a['account'] -eq $old['account'] -and $old['stage'] -ne '1') {
        $f = Join-Path $T.Data 'MQL5\Files\opening_drive_payouts.csv'
        foreach ($l in @(Get-NewPayouts $a.ops $size @(if (Test-Path $f) { Get-Content $f }))) { Add-Content $f $l; $did += "PAYOUT of about `$$(($l -split ',')[1]) seen. " }
    }
    $r = Get-Auto $old $a (Get-Status @(Read-Journals (Join-Path $T.Data 'MQL5\Files\opening_drive_journal.csv')) $size) (Get-Payouts $T)
    if ($r.note) { return $r.note }
    if (-not $r.new -and $r.key -eq $old['stage']) { return $did }
    if (-not $MayRestart -or [int]$a['open_positions'] -gt 0) { return $did }
    $sym = @(Get-Content (Join-Path $T.Data 'openingdrive_start.ini') -Encoding Unicode | Where-Object { $_ -like 'Symbol=*' })[0].Substring(7)
    Close-Terminal $T
    Set-Bot $T @{ symbol = $sym } $r.key $r.size $true $r.n
    Write-Stage $T $a $r.key $r.size $r.n $old $true $r.guess
    return $did + "Settings changed by itself: $((Get-Set $r.key $r.n (Get-Payouts $T)).Name)." + $(if ($r.guess -eq '1' -and $r.new) { ' If that is wrong, double-click START.' })
}
# the one line for the owner: what to do now
function Get-Todo($St, $Old, [double]$Paid, [DateTime]$Today, [DateTime]$CalendarEnd, $Pay = $null) {
    $n = [int]$(if ($Old['challenges']) { $Old['challenges'] } else { 1 }); $net = $Paid - 77 * [Math]::Max(0, $n - 1); $usd = "`$$($net.ToString('N0', $Inv))"
    $days = $(if ($Old['bought']) { ($Today - [DateTime]::ParseExact($Old['bought'], 'yyyy-MM-dd', $Inv)).TotalDays } else { 0 }); $year = $days -ge 365
    if ($St.Say -like '*FAILED. Check*') {
        if ($n -le 1) { return 'The free trial account has probably failed. That costs nothing. Send Claude FOR_CLAUDE.txt.' }
        if ($Paid -le 0 -and $n -ge 3) { return 'The second try has probably FAILED. STOP: do not pay again. Send Claude FOR_CLAUDE.txt.' }
        if ($year -and $net -ge 1755) { return "The account has probably FAILED. Year 1 is over and you are $usd ahead: the next one can be a bigger account at Audacity, a $(if ($net -ge 4941) { '$100K' } elseif ($net -ge 2961) { '$50K' } else { '$25K' }) 2-Step. Ask Claude before you buy." }
        if ($days -le 300 -and $net -ge 500) { return "The account has probably FAILED. You are $usd ahead, all from payouts. Do NOT press Reset yet, ask Claude first: the next one can be a `$25K account (about `$255) or another `$10K." }
        if ($net -ge 616) { return "The account has probably FAILED. You are $usd ahead: next comes the `$111 version with the 3% daily limit. Ask Claude before you buy." }
        return 'The account has probably FAILED. Check the FundingPips dashboard. If so: press Reset there within 7 days and log in to MT5 again if it asks. The bot does the rest.'
    }
    $say = $St.Say; $bal = $St.Balance; $size = 0.0; $refused = $say -like 'PROBLEM: an order was refused*'
    if ($Old['size']) { $size = [double]::Parse($Old['size'], $Inv) }
    if ($null -ne $Pay) {
        $bal = $Pay.Balance
        if ($refused -and $Pay.Paid -and [string]::CompareOrdinal($St.Refused, $Pay.Since) -lt 0) { $say = 'Nothing to do. Leave MT5 open.' }      # FundingPips allows no trades while it processes a payout
    }
    if ($size -gt 0 -and $Old['stage'] -eq '1' -and $bal -ge $size * 1.12 - 0.005) { $say = $Reached }                                              # right after the winning trade
    if ($size -gt 0 -and $Old['stage'] -in '2', '3', '4' -and $null -ne $Pay -and $null -ne $Pay.Day) {
        if ($bal -ge $size * 1.01 -and $Today.Date -ge $Pay.Day) {
            return "PAYOUT DAY. FundingPips dashboard > Rewards > Request Reward, all of it (about `$$(($bal - $size).ToString('N0', $Inv))). No open trade, 15 minutes after the last one. A later date is shown? Then ask on that day. Already asked? Nothing to do." + $(if ($refused) { ' A refused order is normal then.' })
        }
        if ($say -like 'PAYOUT READY*' -and $Today.Date -lt $Pay.Day) { return "PAYOUT SAFE, the bot waits. Ask for it on $($Pay.Day.ToString('d MMMM', $Inv)): FundingPips dashboard > Rewards > Request Reward." }
    }
    if ($n -le 1 -and $say -like 'TARGET REACHED*') { return 'The free trial reached its target. Send Claude FOR_CLAUDE.txt.' }
    if ($say -like 'Nothing*' -and ($CalendarEnd - $Today).TotalDays -lt 24) { return 'The holiday calendar of the bot is running out. Ask Claude for the new ZIP, then double-click START in it.' }
    return $say
}

function Get-CalendarEnd($T) {
    $l = @(Get-Content (Join-Path $T.Data 'MQL5\Files\early_close_2026_27.csv') -ErrorAction SilentlyContinue | Where-Object { $_ -match '^\d{4}\.' })
    if (-not $l.Count) { return (Get-Date).AddYears(1) }
    return [DateTime]::ParseExact($l[-1].Substring(0, 10), 'yyyy.MM.dd', $Inv)
}
function New-Report {
    $out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'FOR_CLAUDE.txt'
    $r = @("OpeningDrive report $(Get-Date -Format 'yyyy-MM-dd HH:mm')")
    foreach ($t in @(Get-Terminals)) {
        foreach ($f in 'pc_probe.txt', 'opening_drive_stage.txt', 'opening_drive_payouts.csv', 'opening_drive_account.txt') { $p = Join-Path $t.Data "MQL5\Files\$f"; if (Test-Path $p) { $r += "== $f"; $r += @(Get-Content $p | Where-Object { $_ -notlike 'account=*' }) } }
    }
    $r += '== journal'; $r += @(Get-AllLines)
    $r += '== night log'; if (Test-Path $Log) { $r += @(Get-Content $Log -Tail 60) }
    [IO.File]::WriteAllLines($out, [string[]]$r)
}

function Install-Mt5 {
    Write-Host 'MT5 is not on this PC yet. Installing it from MetaQuotes, its maker. This takes a few minutes.'
    $exe = Join-Path $env:TEMP 'mt5setup.exe'
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri 'https://download.mql5.com/cdn/web/metaquotes.software.corp/mt5/mt5setup.exe' -OutFile $exe -UseBasicParsing
    $sig = Get-AuthenticodeSignature $exe
    if ($sig.Status -ne 'Valid' -or $sig.SignerCertificate.Subject -notlike '*MetaQuotes*') { throw 'The MT5 installer is not signed by MetaQuotes. Not started. Install MT5 yourself from metatrader5.com.' }
    Start-Process $exe -ArgumentList '/auto' | Out-Null
    $r = Join-Path $env:ProgramFiles 'MetaTrader 5'
    for ($i = 0; $i -lt 120 -and -not ((Test-Path "$r\terminal64.exe") -and (Test-Path "$r\metaeditor64.exe")); $i++) { Start-Sleep -Seconds 5 }
    Start-Sleep -Seconds 30
    # it has to be opened once to create its folders
    if (-not @(Get-Terminals).Count -and (Test-Path "$r\terminal64.exe") -and -not (Get-Process terminal64 -ErrorAction SilentlyContinue)) { Start-Process "$r\terminal64.exe" }
    for ($i = 0; $i -lt 36 -and -not @(Get-Terminals).Count; $i++) { Start-Sleep -Seconds 5 }
    if (-not @(Get-Terminals).Count) { throw 'MT5 was not installed. Install it from metatrader5.com, open it once, then double-click START again.' }
    Start-Sleep -Seconds 20
}
function Select-Terminal {
    if (-not @(Get-Terminals).Count) { Install-Mt5 }
    $a = @(Get-Terminals)
    if ($Terminal) { return $a | Where-Object { $_.Root -eq $Terminal } | Select-Object -First 1 }
    if ($a.Count -eq 1) { return $a[0] }
    $b = @($a | Where-Object { (Get-Stage $_).Count })                       # the one used before
    if ($b.Count -eq 1) { return $b[0] }
    foreach ($x in $a) { if (Ask-Yes "Is this the MT5 you use for FundingPips? $($x.Root)") { return $x } }
    throw 'No MT5 chosen.'
}

# MT5's answers. Not logged in: opens MT5 and waits for you.
function Get-Account($T) {
    while ($true) {
        $p = Invoke-Probe $T
        if ($Offline) { foreach ($k in $script:Fake.Keys) { $p[$k] = "$($script:Fake[$k])" } }
        if ($p['connected'] -eq '1' -and $p['robots_account'] -eq '1' -and $p['account_trading'] -eq '1' -and $p['symbol']) { return $p }
        Write-Host ''
        if ($p['connected'] -eq '1') { Write-Host 'This login may not trade (perhaps it is the read-only password, or the account is closed).' -ForegroundColor Yellow }
        Write-Host 'MT5 opens now. In MT5: File > Login to Trade Account. Type the login, password and server from FundingPips.' -ForegroundColor Yellow
        Write-Host 'Tick "Save password". Never type the password in this window.' -ForegroundColor Yellow
        if (-not @(Get-Proc $T).Count) { Start-Process $T.Exe }
        [void](Read-Answer 'Logged in? Press Enter')
        Close-Terminal $T
    }
}

# puts the bot on the chart with the settings for this stage and checks that it really started
function Set-Bot($T, $P, [string]$Key, [double]$Size, [bool]$NewLog, [int]$N) {
    $s = Get-Set $Key $N (Get-Payouts $T); $files = Join-Path $T.Data 'MQL5\Files'; $j = Join-Path $files 'opening_drive_journal.csv'
    $txt = Convert-Set ([IO.File]::ReadAllText((Get-Src $s.Set))) $Size
    [IO.File]::WriteAllText((Join-Path $T.Data 'MQL5\Presets\openingdrive_now.set'), $txt, [Text.Encoding]::Unicode)
    if ($NewLog -and (Test-Path $j)) { Move-Item $j (Join-Path $files "opening_drive_journal_$(Get-Date -Format 'yyyyMMdd_HHmmss').csv") }
    Start-Robot $T 'OpeningDriveScaled' $P['symbol'] 'openingdrive_now.set'
    for ($i = 0; $i -lt 60 -and -not (Test-Bot $T); $i++) { Start-Sleep -Seconds 2 }
    if (-not (Test-Bot $T)) { throw 'The bot did not start.' }
    $risk = [regex]::Match($txt, $(if ($Key -eq '1') { '(?m)^InpEvalRiskPct=([^\r\n]*)' } else { '(?m)^InpRiskPct=([^\r\n]*)' })).Groups[1].Value
    $want = 'risk ' + ([double]::Parse($risk, $Inv)).ToString('0.00', $Inv) + $(if ($Key -eq '1') { ' challenge' } else { ' funded' })
    $start = @(Read-Journals $j) | Where-Object { $_ -match ',start,' } | Select-Object -Last 1
    if ("$start" -notlike "*$want*") { throw "The bot started with other settings than expected ($want)." }
}

# START while a trade is open: changes nothing, but brings the bot back if the PC was shut down, because it has to close the trade at 4:56am
function Resume-Open($T) {
    if (Test-Bot $T) { Write-Host 'A trade is open. All good, nothing to do. Come back after it has closed.' -ForegroundColor Green; return }
    Write-Host 'A trade is open and the bot was not running. Starting it again...'
    $r = Repair-Bot $T
    if ($r -notin 'running', 'restarted') { throw "The bot did not come back ($r). The stop and the target still work. Double-click START again." }
    Write-Host 'DONE. The bot is running again and looks after the open trade. Leave the PC on until the trade has closed.' -ForegroundColor Green
}

# START in the last 20 minutes before the trade (no message came on the phone). Same login as before: changes no settings, only brings the bot back.
# Another login, or not connected: returns $false and the full setup follows. That closes the old bot first, so it can't trade a new account with old settings.
function Resume-Evening($T, [string]$Account, [int]$Wait = 80) {
    Write-Host 'Checking the bot for tonight, up to 2 minutes. Do not touch MT5.'
    $since = [DateTime]::UtcNow
    $r = Repair-Bot $T
    for ($i = 0; $i -lt $Wait / 4 -and (Get-Written $T) -lt $since; $i++) { Start-Sleep -Seconds 4 }
    if ($r -notin 'running', 'restarted' -or (Get-Written $T) -lt $since -or (Read-Pairs (Join-Path $T.Data 'MQL5\Files\opening_drive_account.txt'))['account'] -ne $Account) { return $false }
    # the wake-up task keeps the PC on until the trade has closed. Windows ignores this start if the task is already running
    if (Get-ScheduledTask 'OpeningDriveNight' -ErrorAction SilentlyContinue) { Start-ScheduledTask 'OpeningDriveNight' }
    Write-Host 'DONE. The bot is running and MT5 is connected. Leave the PC on, it goes to sleep by itself after the trade.' -ForegroundColor Green
    return $true
}

function Invoke-Start {
    $t = Select-Terminal
    $old = Get-Stage $t; $ny = Get-Ny; $m = $ny.Hour * 60 + $ny.Minute
    $evening = -not $Offline -and $ny.DayOfWeek -notin 'Saturday', 'Sunday' -and $m -ge 540 -and $m -le 573
    if (-not $Offline) {
        if ((Get-BotState @(Read-Journals) $ny) -eq 'open') { Resume-Open $t; return }
        if ($evening -and $m -ge 555 -and $old['size'] -and (Resume-Evening $t $old['account'])) { return }
        if ($ny.DayOfWeek -notin 'Saturday', 'Sunday' -and $m -ge 574 -and $m -le 585) { Write-Host 'The market opens about now, so nothing was changed. Double-click START again in half an hour.' -ForegroundColor Yellow; return }
    }
    if ($evening) { Stop-ScheduledTask 'OpeningDriveNight' -ErrorAction SilentlyContinue }      # it would bring the old bot back while this script works
    Write-Host 'Working for 1 to 3 minutes. MT5 opens and closes by itself. Do not touch it.'
    Close-Terminal $t
    Install-Files $t
    $p = Get-Account $t
    if ([int]$p['open_positions'] -gt 0) { throw 'This account has an open trade. Double-click START again after it has closed.' }
    if ($p['robots_terminal'] -ne '1' -or $p['robots_chart'] -ne '1') { throw 'MT5 does not allow robots. In MT5: Tools > Options > Expert Advisors > tick "Allow algorithmic trading". Then double-click START again.' }
    $bal = [double]::Parse($p['balance'], $Inv)
    $n = [int]$(if ($old['challenges']) { $old['challenges'] } else { 0 }); $key = $old['stage']; $size = 0.0
    if ($old['size']) { $size = [double]::Parse($old['size'], $Inv) }
    $new = $old['account'] -ne $p['account']
    $st = Get-Status @(Read-Journals) $size
    $a = Read-Account $t; $f = Join-Path $t.Data 'MQL5\Files\opening_drive_payouts.csv'
    if (-not $new -and $key -ne '1' -and $null -ne $a -and $a['account'] -eq $p['account']) { foreach ($l in @(Get-NewPayouts $a.ops $size @(if (Test-Path $f) { Get-Content $f }))) { Add-Content $f $l } }
    $guess = ''
    if ($new) {
        $size = Get-Size $bal
        if ($size -eq 0) { throw "The balance is $bal. That fits no usual account size." }
        if ($old.Count -and (Ask-Yes 'New account found. Is it the FUNDED account you got after passing?')) { $key = Get-Funded (Get-Payouts $t) $n } else { $key = '1'; $n++ }
    } elseif ($st.Balance -gt 0 -and $st.Balance -le $size * 0.905 -and [Math]::Abs($bal / $size - 1) -lt 0.005) {
        $n++; $new = $true; $key = '1'                                        # the same login, reset after a failure
    } elseif ($old['guess'] -eq '1' -and -not (Ask-Yes "The bot set this account as $(if ($key -eq '1') { 'a CHALLENGE' } else { 'FUNDED' }) by itself. Is that right?")) {
        if ($key -eq '1') { $n = [Math]::Max(1, $n - 1); $key = Get-Funded (Get-Payouts $t) $n } else { $key = '1'; $n++ }
    } elseif ($key -ne '1') {
        $c = @(if (Test-Path $f) { Get-Content $f })
        if ($c.Count) { Write-Host "Payouts already counted: $(($c | ForEach-Object { $x = $_ -split ','; "$($x[0]) `$$($x[1])" }) -join ', ')" }
        if (Ask-Yes 'Has a NEW payout arrived in your bank or wallet that is not counted yet?') {
            $x = 0.0
            while (-not [double]::TryParse((Read-Answer 'How many dollars?').Replace('$', '').Replace(',', ''), 'Float', $Inv, [ref]$x) -or $x -le 0) { }
            Add-Content $f "$(Get-Date -Format 'yyyy-MM-dd'),$($x.ToString($Inv))"
        }
        $key = Get-Funded (Get-Payouts $t) $n
    }
    $newLog = $new -or $key -ne $old['stage']
    Set-Bot $t $p $key $size $newLog $n
    Write-Stage $t $p $key $size $n $old $newLog $guess
    $first = -not (Get-ScheduledTask 'OpeningDriveNight' -ErrorAction SilentlyContinue)
    & (Join-Path $PSScriptRoot 'install.ps1') | Out-Null
    if ($evening) { Start-ScheduledTask 'OpeningDriveNight' }
    $st = Get-Status @(Read-Journals) $size
    Write-Host ''
    Write-Host "DONE. The bot is running ($((Get-Set $key $n (Get-Payouts $t)).Name), $($size.ToString('N0', $Inv)) dollar account)." -ForegroundColor Green
    if ($st.Trades) { Write-Host "Trades so far: $($st.Trades)   Result: $($st.Sum.ToString('+0.00;-0.00;0.00', $Inv))" }
    Write-Host (Get-Todo $st (Get-Stage $t) (Get-Payouts $t) (Get-Date) (Get-CalendarEnd $t) (Get-PayInfo (Read-Account $t) (Get-Stage $t) @(Get-AllLines))) -ForegroundColor Cyan
    Write-Host 'Leave MT5 open. In the evening put the PC to SLEEP, not shut down, and keep it plugged in.'
    if ((Read-Pairs (Join-Path $t.Data 'MQL5\Files\opening_drive_account.txt'))['phone'] -eq '0') { Write-Host $PhoneOff -ForegroundColor Yellow }
    if ($first -and -not $evening -and (Ask-Yes 'Test now that the PC wakes up by itself? It sleeps for about 4 minutes')) { & (Join-Path $PSScriptRoot 'install.ps1') -Test }
}

if ($MyInvocation.InvocationName -ne '.') {
    try { Invoke-Start } catch { Write-Host "STOPPED: $($_.Exception.Message)" -ForegroundColor Red; Write-Host 'Send Claude a photo of this window and the file FOR_CLAUDE.txt from the desktop.' }
    New-Report; Write-Status
}
