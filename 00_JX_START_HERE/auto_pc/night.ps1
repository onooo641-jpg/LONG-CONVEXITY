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

# What to do now: stay, sleep, or sleep with a warning. Minutes are New York minutes after midnight.
function Get-Action([string]$State, [int]$M) {
    if ($State -eq 'open') { if ($M -ge 975) { return 'warn-open' } else { return 'stay' } }   # 16:15: the bot closes at 15:56
    if ($State -eq 'done') { return 'sleep' }
    if ($M -ge 600) { return 'warn-nothing' }                                                 # 10:00 and the bot wrote nothing: holiday or a problem
    return 'stay'
}

function Find-Journals { @(Get-ChildItem "$env:APPDATA\MetaQuotes\Terminal\*\MQL5\Files\opening_drive_journal.csv" -ErrorAction SilentlyContinue) }

function Read-Journals {
    foreach ($j in Find-Journals) {
        try {
            $s = New-Object IO.FileStream($j.FullName, 'Open', 'Read', 'ReadWrite')
            $r = New-Object IO.StreamReader($s); $t = $r.ReadToEnd(); $r.Close()
            $t -split "`r?`n"
        } catch { Say "journal busy, trying again: $($_.Exception.Message)" }
    }
}

function Start-Mt5 {
    foreach ($j in Find-Journals) {
        $o = Join-Path $j.Directory.Parent.Parent.FullName 'origin.txt'
        if (-not (Test-Path $o)) { continue }
        $exe = Join-Path (Get-Content $o -Raw).Trim() 'terminal64.exe'
        if ((Test-Path $exe) -and -not (Get-Process terminal64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $exe })) {
            Say "MT5 was closed: starting $exe"; Start-Process $exe
        }
    }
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

function Enter-Sleep([double]$NeedIdle = 10) {
    Set-Awake $false
    if ([W.N]::IdleMinutes() -lt $NeedIdle) { Say 'someone is using the PC: not putting it to sleep'; return }
    Say 'going to sleep'
    Add-Type -AssemblyName System.Windows.Forms
    [void][Windows.Forms.Application]::SetSuspendState('Suspend', $false, $false)
}

# one file on the desktop that says in plain words what to do
function Write-Status {
    try {
        . (Join-Path $PSScriptRoot 'setup.ps1')
        $s = Get-Status @(Read-Journals) 10000
        [IO.File]::WriteAllLines((Join-Path ([Environment]::GetFolderPath('Desktop')) 'BOT STATUS.txt'), [string[]]@($s.Say, '', "Trades so far: $($s.Trades)", "Result: $($s.Sum.ToString('+0.00;-0.00;0.00'))", "Last trade: $($s.Last)", "Updated: $(Get-Date -Format 'yyyy-MM-dd HH:mm')"))
    } catch { Say "status file not written: $($_.Exception.Message)" }
}

function Start-Night {
    $ny = Get-Ny; $m = $ny.Hour * 60 + $ny.Minute
    if ($ny.DayOfWeek -in 'Saturday', 'Sunday' -or $m -lt 540 -or $m -gt 580) { Say "New York time is $($ny.ToString('HH:mm')): not the right hour"; Enter-Sleep; return }
    Say "awake for tonight's trade (New York $($ny.ToString('HH:mm')))"
    Set-Awake $true
    if ((Find-Journals).Count -eq 0) { Say 'PROBLEM: the bot journal was not found. Is the bot on a chart in MT5?' }
    Start-Mt5
    $sure = 0
    while ($true) {
        Start-Sleep -Seconds 60
        $ny = Get-Ny; $a = Get-Action (Get-BotState @(Read-Journals) $ny) ($ny.Hour * 60 + $ny.Minute)
        if ($a -eq 'stay') { $sure = 0; continue }
        $sure++
        if ($sure -lt 3) { continue }                                                         # three minutes in a row
        if ($a -eq 'warn-open') { Say 'PROBLEM: the bot still shows an open trade after 16:15 New York. The PC stays on. Check MT5.'; return }
        if ($a -eq 'warn-nothing') { Say 'WARNING: the bot wrote nothing by 10:00 New York. US holiday, or MT5 is not connected.' } else { Say 'the bot is done for tonight' }
        Write-Status
        Enter-Sleep
        return
    }
}

if ($MyInvocation.InvocationName -ne '.') {
    Add-Native
    if ($TestWake) { Say 'TEST OK: the PC woke up by itself' } else { Start-Night }
}
