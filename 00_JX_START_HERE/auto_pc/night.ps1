# Wakes with the PC before the New York open, keeps it awake until the bot is done for the night, then lets it sleep.
# It never trades and never closes a trade: the bot in MT5 does that. Log: night_log.txt next to this file.
param([switch]$TestWake)
$ErrorActionPreference = 'Stop'
$Log = Join-Path $PSScriptRoot 'night_log.txt'
$NyZone = [TimeZoneInfo]::FindSystemTimeZoneById('Eastern Standard Time')

function Say($t) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $t" | Tee-Object -FilePath $Log -Append | Out-Host }
function Get-Ny { [TimeZoneInfo]::ConvertTimeFromUtc([DateTime]::UtcNow, $NyZone) }

# Reads the bot's journal. waiting = nothing decided yet, open = a trade is running, done = finished for tonight.
function Get-BotState([string[]]$Lines, [DateTime]$Ny) {
    $today = $Ny.ToString('yyyy.MM.dd'); $since = $Ny.AddDays(-7).ToString('yyyy.MM.dd'); $state = @{}
    foreach ($l in $Lines) {
        $f = $l.Split(',')
        if ($f.Count -lt 5 -or $f[1].Length -lt 10 -or $f[1] -notmatch '^\d{4}\.') { continue }
        $day = $f[1].Substring(0, 10); $who = $f[2]
        if ([string]::CompareOrdinal($day, $since) -ge 0 -and -not $state.ContainsKey($who)) { $state[$who] = 'waiting' }
        if ($day -ne $today) { continue }
        switch ($f[3]) {
            'entry' { if ($f[4] -eq 'ok') { $state[$who] = 'open' } elseif ($state[$who] -ne 'open') { $state[$who] = 'done' } }
            'limit' { if ($f[4] -eq 'placed' -or $f[4] -like 'filled*') { $state[$who] = 'open' } }
            'exit'  { $state[$who] = 'done' }
            'skip'  { if ($state[$who] -ne 'open') { $state[$who] = 'done' } }
            'paper' { if ($state[$who] -ne 'open') { $state[$who] = 'done' } }
        }
    }
    if ($state.Values -contains 'open') { return 'open' }
    if ($state.Count -eq 0 -or $state.Values -contains 'waiting') { return 'waiting' }
    return 'done'
}

# tonight in one line, for the phone
function Get-Result([string[]]$Lines, [DateTime]$Ny) {
    $today = $Ny.ToString('yyyy.MM.dd'); $r = ''
    foreach ($l in $Lines) {
        $f = $l.Split(',')
        if ($f.Count -lt 8 -or -not $f[1].StartsWith($today)) { continue }
        if ($f[3] -eq 'exit') { $r = "Trade closed ($($f[4] -replace '^flat/other$', 'end of the day')): $($f[6] -replace '^(?=\d)', '+'). Balance $($f[7])." }
        elseif ($f[3] -eq 'skip' -and -not $r) { $r = "No trade tonight: $($f[4])." }
    }
    return $r
}

# What to do now: stay, sleep, or sleep with a warning. Minutes are New York minutes after midnight.
function Get-Action([string]$State, [int]$M) {
    if ($State -eq 'open') { if ($M -ge 975) { return 'warn-open' } else { return 'stay' } }   # 16:15: the bot closes at 15:56
    if ($State -eq 'done') { return 'sleep' }
    if ($M -ge 600) { return 'warn-nothing' }                                                 # 10:00 and the bot wrote nothing: holiday or a problem
    return 'stay'
}

function Find-Journals { @(Get-ChildItem "$env:APPDATA\MetaQuotes\Terminal\*\MQL5\Files\opening_drive_journal.csv" -ErrorAction SilentlyContinue) }

function Read-Journals([string]$Only = '') {
    foreach ($j in Find-Journals) {
        if ($Only -and $j.FullName -ne $Only) { continue }
        try {
            $s = New-Object IO.FileStream($j.FullName, 'Open', 'Read', 'ReadWrite')
            $r = New-Object IO.StreamReader($s); $t = $r.ReadToEnd(); $r.Close()
            $t -split "`r?`n"
        } catch { Say "journal busy, trying again: $($_.Exception.Message)" }
    }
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
        if (-not $p.WaitForExit(20000)) { Stop-Process -Id $p.Id -Force; [void]$p.WaitForExit(10000) }      # a window in MT5 blocks closing
    }
}

# Starts MT5 on a new, empty chart page with one robot on one chart, so the bot can never be on two charts.
function Start-Robot($T, [string]$Expert, [string]$Symbol, [string]$SetName) {
    $page = 'OpeningDrive_' + (Get-Date -Format 'yyyyMMdd_HHmmss')
    New-Item -ItemType Directory -Force (Join-Path $T.Data "MQL5\Profiles\Charts\$page") | Out-Null
    $l = @('[Charts]', "ProfileLast=$page", '[Experts]', 'AllowLiveTrading=1', 'AllowDllImport=0', 'Enabled=1', 'Account=0', 'Profile=0', '[StartUp]', "Expert=$Expert", "Symbol=$Symbol", 'Period=M1')
    if ($SetName) { $l += "ExpertParameters=$SetName" }
    $ini = Join-Path $T.Data 'openingdrive_start.ini'
    [IO.File]::WriteAllLines($ini, $l, [Text.Encoding]::Unicode)
    foreach ($old in @(Get-ChildItem (Join-Path $T.Data 'MQL5\Profiles\Charts\OpeningDrive_*') | Sort-Object Name -Descending | Select-Object -Skip 3)) { Remove-Item $old.FullName -Recurse }
    Start-Process $T.Exe -ArgumentList "/config:`"$ini`"" | Out-Null
    Start-Sleep -Seconds 1
}

# Is the bot really running in this MT5? It writes a start line each time it is loaded.
function Test-Bot($T) {
    $p = @(Get-Proc $T)
    if (-not $p.Count) { return $false }
    $since = $p[0].StartTime.ToUniversalTime().AddSeconds(-5)
    $f = Join-Path $T.Data 'MQL5\Files\opening_drive_journal.csv'
    if (-not (Test-Path $f)) { return $false }
    foreach ($l in @(Read-Journals $f)) {
        $x = $l.Split(',')
        if ($x.Count -gt 4 -and $x[3] -eq 'start' -and [DateTime]::ParseExact($x[0], 'yyyy.MM.dd HH:mm:ss', [Globalization.CultureInfo]::InvariantCulture) -ge $since) { return $true }
    }
    return $false
}

# MT5 closed, or open without the bot (after a Windows restart): start it again with the bot on its chart.
function Repair-Bot($T, [int]$Wait = 90) {
    $ini = Join-Path $T.Data 'openingdrive_start.ini'
    if (-not (Test-Path $ini)) { return 'not set up with START.bat' }
    $h = @{}; foreach ($l in Get-Content $ini -Encoding Unicode) { $k, $v = $l -split '=', 2; $h[$k] = $v }
    if ($h['Expert'] -ne 'OpeningDriveScaled') { return 'setup was not finished' }
    if (Test-Bot $T) { return 'running' }
    if (@(Get-Proc $T).Count) { for ($i = 0; $i -lt $Wait / 3 -and -not (Test-Bot $T); $i++) { Start-Sleep -Seconds 3 }; if (Test-Bot $T) { return 'running' } }
    Close-Terminal $T
    Start-Robot $T $h['Expert'] $h['Symbol'] $h['ExpertParameters']
    for ($i = 0; $i -lt $Wait / 3 -and -not (Test-Bot $T); $i++) { Start-Sleep -Seconds 3 }
    if (Test-Bot $T) { return 'restarted' } else { return 'FAILED' }
}

function Start-Mt5 {
    foreach ($t in @(Get-Terminals)) {
        if (Test-Path (Join-Path $t.Data 'openingdrive_start.ini')) {
            $r = Repair-Bot $t
            Say $(if ($r -in 'running', 'restarted') { "bot $r" } else { "PROBLEM: bot $r" })
        } elseif ((Test-Path (Join-Path $t.Data 'MQL5\Files\opening_drive_journal.csv')) -and -not @(Get-Proc $t).Count) {
            Say "MT5 was closed: starting $($t.Exe)"; Start-Process $t.Exe
        }
    }
}

# when the bot last wrote its account file (UTC). It does that once a minute while MT5 is connected and logged in.
function Get-Written($T) {
    $l = @(Get-Content (Join-Path $T.Data 'MQL5\Files\opening_drive_account.txt') -ErrorAction SilentlyContinue | Where-Object { $_ -like 'written=*' })
    if (-not $l.Count) { return [DateTime]::MinValue }
    return [DateTime]::ParseExact($l[0].Substring(8), 'yyyy.MM.dd HH:mm:ss', [Globalization.CultureInfo]::InvariantCulture)
}
# One phone message each evening, about 20 minutes before the trade. If it does not come, this PC is off, asleep, logged out or offline,
# and the owner still has time. Waits for a connected bot until minute $Until (New York).
function Send-Ready([DateTime]$SinceUtc, [int]$Until) {
    try {
        $n = 0
        while ($true) {
            $all = @(Get-Terminals | Where-Object { Test-Path (Join-Path $_.Data 'openingdrive_start.ini') })
            if (-not $all.Count) { return }
            if (-not @($all | Where-Object { (Get-Written $_) -lt $SinceUtc -or -not (Test-Bot $_) }).Count) { break }
            $ny = Get-Ny
            if ($ny.Hour * 60 + $ny.Minute -ge $Until) { Say 'PROBLEM: MT5 is not connected or the bot is not running. No ready message sent.'; return }
            Start-Sleep -Seconds 10
            if ((++$n % 12) -eq 0 -and @($all | Where-Object { -not (Test-Bot $_) }).Count) { Start-Mt5 }
        }
        $at = [TimeZoneInfo]::ConvertTime((Get-Ny).Date.AddMinutes(576), $NyZone, [TimeZoneInfo]::Local).ToString('h:mmtt', [Globalization.CultureInfo]::InvariantCulture).ToLower()
        foreach ($t in $all) { [IO.File]::WriteAllText((Join-Path $t.Data 'MQL5\Files\opening_drive_say.txt'), "Ready. Trade at $at if the US market is open.") }
        Say "ready for the trade at $at"
    } catch { Say "ready message not sent: $($_.Exception.Message)" }
}

function Add-Native {
    Add-Type -Namespace W -Name N -MemberDefinition @'
[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);
[StructLayout(LayoutKind.Sequential)] public struct LII { public uint cbSize; public uint dwTime; }
[DllImport("user32.dll")] static extern bool GetLastInputInfo(ref LII p);
public static double IdleMinutes() { LII l = new LII(); l.cbSize = (uint)Marshal.SizeOf(l); if (!GetLastInputInfo(ref l)) return 0; return unchecked((uint)Environment.TickCount - l.dwTime) / 60000.0; }
'@
}
function Set-Awake([bool]$On) { if ($On) { [void][W.N]::SetThreadExecutionState([uint32]2147483649) } else { [void][W.N]::SetThreadExecutionState([uint32]2147483648) } }

# the FundingPips bot (night.ps1) and the CMC bot (run_cmc.ps1) can share a PC: the last one to finish lets it sleep
function Test-OtherBot {
    try { @(Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $PID -and "$($_.CommandLine)" -match '-File "?[^"]*(run_cmc|night)\.ps1|bot\.py"? (run|guard)' }).Count -gt 0 } catch { $false }
}
function Enter-Sleep([double]$NeedIdle = 10) {
    Set-Awake $false
    if (Test-OtherBot) { Say 'the other bot is still working: not going to sleep'; return }
    if ([W.N]::IdleMinutes() -lt $NeedIdle) { Say 'someone is using the PC: not putting it to sleep'; return }
    Say 'going to sleep'
    Add-Type -AssemblyName System.Windows.Forms
    [void][Windows.Forms.Application]::SetSuspendState('Suspend', $false, $false)
}

# one file on the desktop that says in plain words what to do; the same line goes to the phone when it is new, and again every 3 days
function Write-Status([string]$News = '', [string]$Result = '') {
    try {
        . (Join-Path $PSScriptRoot 'setup.ps1')
        $z = 10000.0; $g = @{}; $paid = 0.0; $end = (Get-Date).AddYears(1); $mine = $null; $pay = $null
        foreach ($t in @(Get-Terminals)) { $x = Get-Stage $t; if ($x['size']) { $g = $x; $mine = $t; $z = [double]::Parse($g['size'], $Inv); $paid = Get-Payouts $t; $end = Get-CalendarEnd $t; $pay = Get-PayInfo (Read-Account $t) $x @(Get-AllLines) } }
        $s = Get-Status @(Read-Journals) $z
        $todo = if ($News -like 'NEW ACCOUNT*' -or $News -like 'MT5 IS NOT*') { $News } else { Get-Todo $s $g $paid (Get-Date) $end $pay }
        New-Report
        $l = @($todo, '')
        if ($News -and $News -ne $todo) { $l += $News, '' }
        if ($g['stage']) { $l += "Settings now: $((Get-Set $g['stage'] ([int]$g['challenges']) $paid).Name)" }
        if ($mine -and (Read-Pairs (Join-Path $mine.Data 'MQL5\Files\opening_drive_account.txt'))['phone'] -eq '0') { $l += $PhoneOff }
        if ($g['bought'] -and ((Get-Date) - [DateTime]::ParseExact($g['bought'], 'yyyy-MM-dd', $Inv)).TotalDays -ge 365) { $l += 'Year 1 is over: if this account fails, ask Claude which size comes next.' }
        [IO.File]::WriteAllLines((Join-Path ([Environment]::GetFolderPath('Desktop')) 'BOT STATUS.txt'), [string[]]($l + @("Trades so far: $($s.Trades)", "Result: $($s.Sum.ToString('+0.00;-0.00;0.00', $Inv))", "Last trade: $($s.Last)", "Updated: $(Get-Date -Format 'yyyy-MM-dd HH:mm')")))
        if ($mine) {
            $f = Join-Path $mine.Data 'MQL5\Files\opening_drive_said.txt'; $m = "$News$(if ($todo -notlike 'Nothing*' -and $todo -ne $News) { " $todo" })".Trim()
            $was = @(if (Test-Path $f) { Get-Content $f })
            if ($m -and -not ($was.Count -gt 1 -and $was[0] -eq $m -and ((Get-Date) - [DateTime]::ParseExact($was[1], 'yyyy-MM-dd HH:mm', $Inv)).TotalDays -lt 3)) {
                [IO.File]::WriteAllText((Join-Path $mine.Data 'MQL5\Files\opening_drive_say.txt'), $m)
                [IO.File]::WriteAllLines($f, [string[]]@($m, (Get-Date -Format 'yyyy-MM-dd HH:mm')))
            } elseif ($Result) { [IO.File]::WriteAllText((Join-Path $mine.Data 'MQL5\Files\opening_drive_say.txt'), $Result) }
        }
    } catch { Say "status file not written: $($_.Exception.Message)" }
}

# payouts, resets and new logins: noticed without anybody at the PC. Waits for the bot's fresh account file until minute $Until (New York).
function Update-Bot([DateTime]$SinceUtc, [int]$Until, [bool]$Late) {
    $news = ''
    try {
        . (Join-Path $PSScriptRoot 'setup.ps1')
        foreach ($t in @(Get-Terminals | Where-Object { (Get-Stage $_).Count })) {
            while ($true) {
                $a = Read-Account $t; $ny = Get-Ny; $m = $ny.Hour * 60 + $ny.Minute
                if ($null -ne $a -and [DateTime]::ParseExact($a['written'], 'yyyy.MM.dd HH:mm:ss', $Inv) -ge $SinceUtc) { break }
                if ($Late -or $m -ge $Until) { break }
                Start-Sleep -Seconds 10
            }
            $x = Invoke-Auto $t $SinceUtc ($Late -or $m -lt $Until)
            if ($x) { Say $x; $news = $x }
        }
    } catch { Say "PROBLEM: settings not changed: $($_.Exception.Message)"; Start-Mt5 }
    return $news
}

function Start-Night {
    $ny = Get-Ny; $m = $ny.Hour * 60 + $ny.Minute
    if ($ny.DayOfWeek -in 'Saturday', 'Sunday' -or $m -lt 540 -or $m -gt 580) { Say "New York time is $($ny.ToString('HH:mm')): not the right hour"; Enter-Sleep; return }
    Say "awake for tonight's trade (New York $($ny.ToString('HH:mm')))"
    Set-Awake $true
    if ((Find-Journals).Count -eq 0) { Say 'PROBLEM: the bot journal was not found. Is the bot on a chart in MT5?' }
    $woke = [DateTime]::UtcNow
    Start-Mt5
    Send-Ready $woke.AddSeconds(60) 570                                                        # about 09:14. The minute gives the network time to come back
    $news = Update-Bot $woke 564 $false                                                        # until 09:24, twelve minutes before the entry
    if ($news) { Write-Status $news }
    $sure = 0; $min = 0; $res = ''
    while ($true) {
        Start-Sleep -Seconds 60
        if ((++$min % 10) -eq 0 -and @(Get-Terminals | Where-Object { (Test-Path (Join-Path $_.Data 'openingdrive_start.ini')) -and -not (Test-Bot $_) }).Count) { Say 'the bot is gone: starting it again'; Start-Mt5 }
        $ny = Get-Ny; $a = Get-Action (Get-BotState @(Read-Journals) $ny) ($ny.Hour * 60 + $ny.Minute)
        if ($a -eq 'stay') { $sure = 0; continue }
        $sure++
        if ($sure -lt 3) { continue }                                                         # three minutes in a row
        if ($a -eq 'warn-open') { Say 'PROBLEM: the bot still shows an open trade after 16:15 New York. The PC stays on. Check MT5.'; return }
        if ($a -eq 'warn-nothing') {
            $on = @(Get-ChildItem "$env:APPDATA\MetaQuotes\Terminal\*\MQL5\Files\opening_drive_account.txt" -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTimeUtc -gt [DateTime]::UtcNow.AddMinutes(-15) }).Count
            if ($on) { Say 'WARNING: the bot wrote nothing by 10:00 New York, but MT5 is connected. Probably a US holiday.'; $res = 'No trade tonight. The US market was probably closed.' } else { $news = 'MT5 IS NOT LOGGED IN, no trade tonight. Log in to MT5 and tick Save password.'; Say "PROBLEM: $news" }
        } else { Say 'the bot is done for tonight' }
        if ($a -eq 'sleep') { $x = Update-Bot ([DateTime]::UtcNow.AddMinutes(-3)) 0 $true; if ($x) { $news = $x } }
        if (-not $res) { $res = Get-Result @(Read-Journals) (Get-Ny) }
        Write-Status $news $res
        Start-Sleep -Seconds 75                                                                # the bot sends the phone message within a minute
        Enter-Sleep
        return
    }
}

if ($MyInvocation.InvocationName -ne '.') {
    Add-Native
    if ($TestWake) { Say 'TEST OK: the PC woke up by itself' } else { Start-Night }
}
