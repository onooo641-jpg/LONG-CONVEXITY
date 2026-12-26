# START.bat opens this. No menu: it looks at MT5, works out what to do, does it, and asks a yes/no question only when it cannot know.
# It never trades and never asks for a password.
param([string]$Terminal = '', [switch]$Offline)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'night.ps1')
$Answers = $null                                             # the test fills these in instead of a person
$Fake = $null

$Sets = @{
    '1' = @{ Name = 'challenge or free trial';                    Set = 'fundingpips10k_challenge_budget154.set' }
    '2' = @{ Name = 'funded, before the first payout';            Set = 'fundingpips10k_funded.set' }
    '3' = @{ Name = 'funded, after the first payout';             Set = 'fundingpips10k_funded_after_first_payout.set' }
    '4' = @{ Name = 'funded, payouts well above the fees';        Set = 'fundingpips10k_funded_once_300_ahead.set' }
}
$Inv = [Globalization.CultureInfo]::InvariantCulture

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
    $n = 0; $sum = 0.0; $bal = 0.0; $last = ''; $say = 'Nothing to do. Leave MT5 open.'
    foreach ($l in $Lines) {
        $f = $l.Split(',')
        if ($f.Count -lt 8 -or $f[1] -notmatch '^\d{4}\.') { continue }
        if ($f[3] -eq 'exit') {
            $n++; $p = 0.0; $b = 0.0; $inv = [Globalization.CultureInfo]::InvariantCulture
            [void][double]::TryParse($f[6], 'Any', $inv, [ref]$p); [void][double]::TryParse($f[7], 'Any', $inv, [ref]$b)
            $sum += $p; $bal = $b; $last = "$($f[1].Substring(0,10)) $($f[4]) $($p.ToString('+0.00;-0.00', $inv))"
            $say = 'Nothing to do. Leave MT5 open.'
        }
        if ($f[3] -eq 'skip' -and $f[4] -like 'challenge target reached*') { $say = 'TARGET REACHED. Check the FundingPips dashboard. When you have the funded login: log in to it in MT5, then double-click START.' }
        if ($f[3] -eq 'skip' -and $f[4] -like 'payout secured*') { $say = 'PAYOUT READY. Request it on the FundingPips dashboard as soon as it lets you. When it arrives: double-click START.' }
        if ($f[3] -eq 'entry' -and $f[4] -eq 'FAILED') { $say = 'PROBLEM: an order was refused. Send Claude FOR_CLAUDE.txt from the desktop.' }
    }
    if ($bal -gt 0 -and $Size -gt 0 -and $bal -le $Size * 0.905) { $say = 'The account has probably FAILED. Check the FundingPips dashboard and tell Claude before you pay again.' }
    return [pscustomobject]@{ Trades = $n; Sum = $sum; Balance = $bal; Last = $last; Say = $say }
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

function New-Report {
    $out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'FOR_CLAUDE.txt'
    $r = @("OpeningDrive report $(Get-Date -Format 'yyyy-MM-dd HH:mm')")
    foreach ($t in @(Get-Terminals)) {
        foreach ($f in 'pc_probe.txt', 'opening_drive_stage.txt', 'opening_drive_payouts.csv') { $p = Join-Path $t.Data "MQL5\Files\$f"; if (Test-Path $p) { $r += "== $f"; $r += @(Get-Content $p | Where-Object { $_ -notlike 'account=*' }) } }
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
function Set-Bot($T, $P, [string]$Key, [double]$Size, [bool]$NewLog) {
    $s = $Sets[$Key]; $files = Join-Path $T.Data 'MQL5\Files'; $j = Join-Path $files 'opening_drive_journal.csv'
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

function Invoke-Start {
    $t = Select-Terminal
    $old = Get-Stage $t; $ny = Get-Ny; $m = $ny.Hour * 60 + $ny.Minute
    if (-not $Offline) {
        if ((Get-BotState @(Read-Journals) $ny) -eq 'open') { Write-Host 'A trade is open. All good, nothing to do. Come back after it has closed.' -ForegroundColor Green; return }
        if ($ny.DayOfWeek -notin 'Saturday', 'Sunday' -and $m -ge 555 -and $m -le 585) { Write-Host 'The market opens about now, so nothing was changed. Double-click START again in half an hour.' -ForegroundColor Yellow; return }
    }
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
    if ($new) {
        $size = Get-Size $bal
        if ($size -eq 0) { throw "The balance is $bal. That fits no usual account size." }
        if ($old.Count -and (Ask-Yes 'New account found. Is it the FUNDED account you got after passing?')) { $key = Get-Funded (Get-Payouts $t) $n } else { $key = '1'; $n++ }
    } elseif ($key -eq '1' -and $st.Balance -gt 0 -and $st.Balance -le $size * 0.905 -and [Math]::Abs($bal / $size - 1) -lt 0.005) {
        $n++; $new = $true                                                    # the same login, reset after a failure
    } elseif ($key -ne '1') {
        if (Ask-Yes 'Has a NEW payout arrived in your bank or wallet since last time?') {
            $x = 0.0
            while (-not [double]::TryParse((Read-Answer 'How many dollars?').Replace('$', '').Replace(',', ''), 'Float', $Inv, [ref]$x) -or $x -le 0) { }
            Add-Content (Join-Path $t.Data 'MQL5\Files\opening_drive_payouts.csv') "$(Get-Date -Format 'yyyy-MM-dd'),$($x.ToString($Inv))"
        }
        $key = Get-Funded (Get-Payouts $t) $n
    }
    $newLog = $new -or $key -ne $old['stage']
    Set-Bot $t $p $key $size $newLog
    [IO.File]::WriteAllLines((Join-Path $t.Data 'MQL5\Files\opening_drive_stage.txt'), [string[]]@("account=$($p['account'])", "stage=$key", "settings=$($Sets[$key].Set)", "size=$($size.ToString($Inv))", "challenges=$n", "since=$(if ($newLog) { Get-Date -Format 'yyyy-MM-dd HH:mm' } else { $old['since'] })"))
    $first = -not (Get-ScheduledTask 'OpeningDriveNight' -ErrorAction SilentlyContinue)
    & (Join-Path $PSScriptRoot 'install.ps1') | Out-Null
    $st = Get-Status @(Read-Journals) $size
    Write-Host ''
    Write-Host "DONE. The bot is running ($($Sets[$key].Name), $($size.ToString('N0', $Inv)) dollar account)." -ForegroundColor Green
    if ($st.Trades) { Write-Host "Trades so far: $($st.Trades)   Result: $($st.Sum.ToString('+0.00;-0.00;0.00', $Inv))" }
    Write-Host $st.Say -ForegroundColor Cyan
    Write-Host 'Leave MT5 open. In the evening put the PC to SLEEP, not shut down, and keep it plugged in.'
    if ($first -and (Ask-Yes 'Test now that the PC wakes up by itself? It sleeps for about 4 minutes')) { & (Join-Path $PSScriptRoot 'install.ps1') -Test }
}

if ($MyInvocation.InvocationName -ne '.') {
    try { Invoke-Start } catch { Write-Host "STOPPED: $($_.Exception.Message)" -ForegroundColor Red; Write-Host 'Send Claude a photo of this window and the file FOR_CLAUDE.txt from the desktop.' }
    New-Report; Write-Status
}
