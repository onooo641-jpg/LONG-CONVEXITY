# START.bat opens this. It puts the bot on the right chart with the right settings, switches settings when you pass or get
# paid, sets up the nightly wake-up and makes the report for Claude. It never trades, never sees or asks for a password.
param([string]$Do = '', [string]$Terminal = '', [switch]$Offline, [switch]$Yes, [switch]$NoWake)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'night.ps1')

$Stages = [ordered]@{
    '1' = @{ Name = 'Free trial, or a new / reset $77 account'; Set = 'fundingpips10k_challenge_budget154.set' }
    '2' = @{ Name = 'I passed: new funded account';             Set = 'fundingpips10k_funded.set' }
    '3' = @{ Name = 'My first payout has arrived';              Set = 'fundingpips10k_funded_after_first_payout.set' }
    '4' = @{ Name = 'Payouts are $308 or more above all fees';  Set = 'fundingpips10k_funded_once_300_ahead.set' }
}

# files: next to this script (the ZIP) or in the repo
function Get-Src([string]$Name) {
    foreach ($d in $PSScriptRoot, (Join-Path $PSScriptRoot '..\presets'), (Join-Path $PSScriptRoot '..\..\mt5')) {
        $p = Join-Path $d $Name
        if (Test-Path $p) { return (Resolve-Path $p).Path }
    }
    throw "File missing: $Name. Unpack the whole ZIP first, then start START.bat from the unpacked folder."
}

# every MT5 on this PC that has been opened once
function Get-Terminals {
    foreach ($o in @(Get-ChildItem "$env:APPDATA\MetaQuotes\Terminal\*\origin.txt" -ErrorAction SilentlyContinue)) {
        $root = (Get-Content $o.FullName -Raw).Trim()
        if (Test-Path (Join-Path $root 'terminal64.exe')) {
            [pscustomobject]@{ Root = $root; Exe = (Join-Path $root 'terminal64.exe'); Data = $o.Directory.FullName }
        }
    }
}
function Get-Proc($T) { @(Get-Process terminal64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $T.Exe }) }
function Close-Terminal($T) {
    foreach ($p in Get-Proc $T) {
        [void]$p.CloseMainWindow()
        if (-not $p.WaitForExit(30000)) { throw 'MT5 did not close. Close it yourself (File > Exit), then try again.' }
    }
}

# the settings text with the account size of this account
function Convert-Set([string]$Text, [double]$Size) { [regex]::Replace($Text, '(?m)^InpAccountSize=[^\r\n]*', "InpAccountSize=$($Size.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture))") }
function Get-Size([double]$Balance) {
    foreach ($s in 5000, 10000, 25000, 50000, 100000, 200000) { if ([Math]::Abs($Balance / $s - 1) -le 0.13) { return [double]$s } }
    return 0.0
}

# Starts MT5 on a new, empty chart page with one robot on one chart, so the bot can never be on two charts.
function Start-Robot($T, [string]$Expert, [string]$Symbol, [string]$SetName) {
    $page = 'OpeningDrive_' + (Get-Date -Format 'yyyyMMdd_HHmmss')
    New-Item -ItemType Directory -Force (Join-Path $T.Data "MQL5\Profiles\Charts\$page") | Out-Null
    $l = @('[Charts]', "ProfileLast=$page", '[Experts]', 'AllowLiveTrading=1', 'AllowDllImport=0', 'Enabled=1', 'Account=0', 'Profile=0', '[StartUp]', "Expert=$Expert", "Symbol=$Symbol", 'Period=M1')
    if ($SetName) { $l += "ExpertParameters=$SetName" }
    $ini = Join-Path $T.Data 'openingdrive_start.ini'
    [IO.File]::WriteAllLines($ini, $l, [Text.Encoding]::Unicode)
    Start-Process $T.Exe -ArgumentList "/config:`"$ini`"" | Out-Null
    Start-Sleep -Seconds 1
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
    throw 'MT5 did not answer. Open MT5, check that you are logged in (bottom right shows numbers, not "No connection"), then try again.'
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
        if (-not (Test-Path $ex)) { throw "The bot could not be built ($n). Send Claude a photo of this window." }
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
        if ($f[3] -eq 'skip' -and $f[4] -like 'challenge target reached*') { $say = 'TARGET REACHED. Check the FundingPips dashboard. When you have the funded login: START.bat, choice 2.' }
        if ($f[3] -eq 'skip' -and $f[4] -like 'payout secured*') { $say = 'PAYOUT READY. Request it on the FundingPips dashboard as soon as it lets you. When it arrives: START.bat, choice 3.' }
        if ($f[3] -eq 'entry' -and $f[4] -eq 'FAILED') { $say = 'PROBLEM: an order was refused. Make the report (choice 5) and send it to Claude.' }
    }
    if ($bal -gt 0 -and $Size -gt 0 -and $bal -le $Size * 0.905) { $say = 'The account has probably FAILED. Check the FundingPips dashboard and tell Claude before you pay again.' }
    return [pscustomobject]@{ Trades = $n; Sum = $sum; Balance = $bal; Last = $last; Say = $say }
}
function Get-AllLines { @(foreach ($j in Find-Journals) { foreach ($o in @(Get-ChildItem (Join-Path $j.DirectoryName 'opening_drive_journal_*.csv') -ErrorAction SilentlyContinue)) { Get-Content $o.FullName } }) + @(Read-Journals) }

function New-Report {
    $out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'FOR_CLAUDE.txt'
    $r = @("OpeningDrive report $(Get-Date -Format 'yyyy-MM-dd HH:mm')")
    foreach ($t in @(Get-Terminals)) {
        foreach ($f in 'pc_probe.txt', 'opening_drive_stage.txt') { $p = Join-Path $t.Data "MQL5\Files\$f"; if (Test-Path $p) { $r += "== $f"; $r += @(Get-Content $p) } }
    }
    $r += '== journal'; $r += @(Get-AllLines)
    $r += '== night log'; if (Test-Path $Log) { $r += @(Get-Content $Log -Tail 60) }
    [IO.File]::WriteAllLines($out, [string[]]$r)
    return $out
}

function Select-Terminal {
    $a = @(Get-Terminals)
    if ($Terminal) { return $a | Where-Object { $_.Root -eq $Terminal } | Select-Object -First 1 }
    if ($a.Count -eq 0) { throw 'MT5 is not installed yet, or was never opened. Install it, log in with your FundingPips login (tick "Save password"), then start START.bat again.' }
    if ($a.Count -eq 1) { return $a[0] }
    Write-Host 'More than one MT5 is installed:'
    for ($i = 0; $i -lt $a.Count; $i++) { Write-Host "  $($i + 1)  $($a[$i].Root)" }
    $k = [int](Read-Host 'Which one is the FundingPips one? Type its number')
    return $a[$k - 1]
}

function Set-Stage([string]$Key) {
    $s = $Stages[$Key]; $t = Select-Terminal
    if (-not $t) { throw 'That MT5 was not found.' }
    $ny = Get-Ny; $m = $ny.Hour * 60 + $ny.Minute
    if (-not $Offline) {
        if ((Get-BotState @(Read-Journals) $ny) -eq 'open') { throw 'A trade is open right now. Do this after it has closed.' }
        if ($ny.DayOfWeek -notin 'Saturday', 'Sunday' -and $m -ge 560 -and $m -le 585) { throw 'The market opens about now. Try again in half an hour.' }
    }
    if (-not $Yes) {
        Write-Host ''
        Write-Host 'First: MT5 must be logged in to the right account (File > Login to Trade Account, tick "Save password").'
        if ($Key -eq '2') { Write-Host 'Use the NEW login FundingPips sent you after you passed.' }
        [void](Read-Host 'Logged in? Press Enter')
    }
    Write-Host 'Working. MT5 opens and closes by itself for 1 to 2 minutes. Do not touch it.'
    Close-Terminal $t
    Install-Files $t
    $p = Invoke-Probe $t
    if (-not $p['symbol']) { throw 'No Nasdaq 100 symbol was found. Check that MT5 is logged in, then try again.' }
    if (-not $Offline) {
        if ($p['connected'] -ne '1') { throw 'MT5 is not connected. Log in again and tick "Save password", then try again.' }
        if ($p['robots_account'] -ne '1' -or $p['account_trading'] -ne '1') { throw 'This login may not trade with robots. Is it the right login (not the read-only one)? If yes, tell Claude.' }
        if ([int]$p['open_positions'] -gt 0) { throw 'This account has an open trade. Do this after it has closed.' }
    }
    if ($p['robots_terminal'] -ne '1' -or $p['robots_chart'] -ne '1') { throw 'MT5 does not allow robots. In MT5: Tools > Options > Expert Advisors > tick "Allow algorithmic trading", then try again.' }
    $size = 10000.0
    if (-not $Offline) {
        $size = Get-Size ([double]::Parse($p['balance'], [Globalization.CultureInfo]::InvariantCulture))
        if ($size -eq 0) { throw "The balance is $($p['balance']). That fits no usual account size. Tell Claude this number." }
    }
    $preset = 'openingdrive_now.set'
    $txt = Convert-Set ([IO.File]::ReadAllText((Get-Src $s.Set))) $size
    [IO.File]::WriteAllText((Join-Path $t.Data "MQL5\Presets\$preset"), $txt, [Text.Encoding]::Unicode)
    $files = Join-Path $t.Data 'MQL5\Files'; $j = Join-Path $files 'opening_drive_journal.csv'
    if (Test-Path $j) { Move-Item $j (Join-Path $files "opening_drive_journal_$(Get-Date -Format 'yyyyMMdd_HHmmss').csv") }      # each account gets its own log
    Start-Robot $t 'OpeningDriveScaled' $p['symbol'] $preset
    for ($i = 0; $i -lt 60 -and -not (Test-Path $j); $i++) { Start-Sleep -Seconds 2 }
    if (-not (Test-Path $j)) { throw 'The bot did not start. Make the report (choice 5) and send it to Claude.' }
    Start-Sleep -Seconds 2
    $risk = [regex]::Match($txt, $(if ($Key -eq '1') { '(?m)^InpEvalRiskPct=([^\r\n]*)' } else { '(?m)^InpRiskPct=([^\r\n]*)' })).Groups[1].Value
    $want = 'risk ' + ([double]::Parse($risk, [Globalization.CultureInfo]::InvariantCulture)).ToString('0.00', [Globalization.CultureInfo]::InvariantCulture) + $(if ($Key -eq '1') { ' challenge' } else { ' funded' })
    $start = @(Read-Journals) | Where-Object { $_ -match ',start,' } | Select-Object -Last 1
    if ("$start" -notlike "*$want*") { throw "The bot started with other settings than expected ($want). Make the report (choice 5) and send it to Claude." }
    Set-Content (Join-Path $files 'opening_drive_stage.txt') "stage=$Key`r`nsettings=$($s.Set)`r`nsize=$size`r`nsince=$(Get-Date -Format 'yyyy-MM-dd HH:mm')"
    if (-not $NoWake) { & (Join-Path $PSScriptRoot 'install.ps1') }
    Write-Host ''
    Write-Host "DONE. The bot runs on $($p['symbol']), account size `$$size, $want." -ForegroundColor Green
    if ($p['contract_size'] -ne '20.00' -or $p['volume_step'] -ne '0.01') { Write-Host "NOTE for Claude: contract size $($p['contract_size']), volume step $($p['volume_step']) (expected 20 and 0.01)." -ForegroundColor Yellow }
    Write-Host 'Leave MT5 open. In the evening put the PC to SLEEP (not shut down), plugged in.'
}

function Show-Menu {
    while ($true) {
        $st = Get-Status @(Read-Journals) 10000
        Write-Host ''
        Write-Host "Trades so far: $($st.Trades)   Result: $($st.Sum.ToString('+0.00;-0.00;0.00'))   Last: $($st.Last)"
        Write-Host $st.Say -ForegroundColor Cyan
        Write-Host ''
        foreach ($k in $Stages.Keys) { Write-Host "  $k  $($Stages[$k].Name)" }
        Write-Host '  5  Make the report for Claude (a file on the desktop)'
        Write-Host '  6  Test that the PC wakes up by itself (it sleeps for about 4 minutes)'
        Write-Host '  7  Stop waking the PC'
        Write-Host '  0  Close this window'
        $c = (Read-Host 'Type a number').Trim()
        try {
            if ($c -eq '0') { return }
            elseif ($Stages.Contains($c)) { Set-Stage $c }
            elseif ($c -eq '5') { Write-Host "Saved: $(New-Report). Send that file to Claude." -ForegroundColor Green }
            elseif ($c -eq '6') { & (Join-Path $PSScriptRoot 'install.ps1') -Test }
            elseif ($c -eq '7') { & (Join-Path $PSScriptRoot 'install.ps1') -Remove }
        } catch { Write-Host "STOPPED: $($_.Exception.Message)" -ForegroundColor Red }
    }
}

if ($MyInvocation.InvocationName -ne '.') {
    if ($Do -eq 'report') { New-Report } elseif ($Do) { Set-Stage $Do } else { Show-Menu }
}
