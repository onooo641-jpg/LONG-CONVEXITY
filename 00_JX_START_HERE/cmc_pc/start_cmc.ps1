# START.bat opens this. It installs the CMC bot on this PC, asks for the key once, and sets the wake-up. It never trades.
param([switch]$Again)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$ProgressPreference = 'SilentlyContinue'
$Answers = $null                                             # the test fills these in instead of a person
$Dir = Join-Path $env:LOCALAPPDATA 'CmcBot'
$PyUrl = 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip'
$PySha = '4acbed6dd1c744b0376e3b1cf57ce906f9dc9e95e68824584c8099a63025a3c3'

function Read-Answer([string]$q, [switch]$Hidden) {
    if ($null -ne $script:Answers) { $a, $script:Answers = $script:Answers; $script:Answers = @($script:Answers); return "$a" }
    if (-not $Hidden) { return Read-Host $q }
    $p = [Runtime.InteropServices.Marshal]::SecureStringToBSTR((Read-Host $q -AsSecureString))
    try { return [Runtime.InteropServices.Marshal]::PtrToStringBSTR($p) } finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($p) }
}
function Ask-Yes([string]$q) { while ($true) { $a = (Read-Answer "$q (Y/N)").Trim().ToUpper(); if ($a -in 'Y', 'YES') { return $true }; if ($a -in 'N', 'NO') { return $false } } }

function Install-Bot {
    New-Item -ItemType Directory -Force $Dir | Out-Null
    foreach ($n in 'bot.py', 'run_cmc.ps1', 'night.ps1', 'early_close_2026_27.csv') { Copy-Item (Join-Path $PSScriptRoot $n) $Dir -Force }
    $py = Join-Path $Dir 'python\python.exe'
    if (-not (Test-Path $py)) {
        Write-Host 'Downloading Python (11 MB) ...'
        $zip = Join-Path $Dir 'python.zip'
        Invoke-WebRequest $PyUrl -OutFile $zip -UseBasicParsing
        $h = (Get-FileHash $zip -Algorithm SHA256).Hash.ToLower()
        if ($h -ne $PySha) { Remove-Item $zip; throw "The Python download is not the expected file ($h). Try again later." }
        Expand-Archive $zip (Join-Path $Dir 'python') -Force
        Remove-Item $zip
    }
    return $py
}

# The FundingPips bot puts the PC to sleep when it is done: an older copy of it does not know that the CMC bot may still have a trade open.
function Update-Night {
    $t = Get-ScheduledTask -TaskName 'OpeningDriveNight' -ErrorAction SilentlyContinue
    if (-not $t) { return }
    if ("$($t.Actions[0].Arguments)" -match '-File "([^"]+night\.ps1)"') {
        $f = $Matches[1]
        if ((Test-Path $f) -and -not (Select-String -Path $f -Pattern 'run_cmc' -Quiet)) { Copy-Item (Join-Path $PSScriptRoot 'night.ps1') $f -Force; Write-Host 'The FundingPips bot on this PC now waits for the CMC bot before it lets the PC sleep.' }
    }
}

function Register-Bot {
    foreach ($v in '/SETACVALUEINDEX', '/SETDCVALUEINDEX') { powercfg $v SCHEME_CURRENT SUB_SLEEP RTCWAKE 1 }
    powercfg /SETACTIVE SCHEME_CURRENT
    $run = Join-Path $Dir 'run_cmc.ps1'
    $act = { param($x) New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Minimized -File `"$run`"$x" }
    $days = 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'
    # 09:12 New York is 13:12 UTC in US summer time and 14:12 UTC in winter; the bot ignores the wrong one
    $trg = foreach ($h in 13, 14) { New-ScheduledTaskTrigger -Weekly -DaysOfWeek $days -At ([DateTime]::SpecifyKind([DateTime]::UtcNow.Date.AddHours($h).AddMinutes(12), 'Utc').ToLocalTime()) }
    $set = New-ScheduledTaskSettingsSet -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 9) -MultipleInstances IgnoreNew
    Register-ScheduledTask -TaskName 'CmcBotNight' -Action (& $act '') -Trigger $trg -Settings $set -Force | Out-Null
    # every 10 minutes while the PC is on: takes over an open trade if the bot was closed or the PC restarted. Does not wake the PC.
    $g = New-ScheduledTaskTrigger -Once -At (Get-Date).Date -RepetitionInterval (New-TimeSpan -Minutes 10)
    $gs = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 9) -MultipleInstances IgnoreNew
    $ga = New-ScheduledTaskAction -Execute (Join-Path $Dir 'python\pythonw.exe') -Argument "`"$(Join-Path $Dir 'bot.py')`" guard"
    Register-ScheduledTask -TaskName 'CmcBotGuard' -Action $ga -Trigger $g -Settings $gs -Force | Out-Null
    return @($trg | ForEach-Object { ([DateTime]$_.StartBoundary).ToString('HH:mm') })
}

function Start-Setup {
    Write-Host ''
    Write-Host 'CMC BOT: setup'
    Write-Host ''
    $py = Install-Bot
    try { [void](Invoke-WebRequest 'https://trader-api.match-trader.com/' -UseBasicParsing -TimeoutSec 15) } catch { }        # lets Windows fetch the site's certificate
    $key = Join-Path $Dir 'cmc_key.txt'
    $stage = $null
    if ((Test-Path $key) -and -not (Ask-Yes 'A key is already saved. Is it for the account you trade now?')) { Remove-Item $key }
    $prog = if (Ask-Yes 'Is it a CLASSIC account (two phases, $99)? N = Direct') { 'classic' } else { 'direct' }
    $phase = '1'; $extra = ''
    if (Ask-Yes 'Is it a FUNDED account (you already passed)?') { $stage = if (Ask-Yes 'Has CMC ever paid you, on any account?') { 'paid' } else { 'funded' } }
    else { $stage = 'challenge'; if ($prog -eq 'classic' -and (Ask-Yes 'Does CMC say PHASE 2 (or step 2)?')) { $phase = '2' }; if ($prog -eq 'classic' -and (Ask-Yes 'Did you tick NO MINIMUM TRADING DAYS when you bought it?')) { $extra = 'nodays' } }
    while ($true) {
        $env:CMC_TOKEN = ''
        if (-not (Test-Path $key)) {
            Write-Host ''
            Write-Host 'In the CMC platform open the menu, API Access, make a key with FULL access for 1 year, and copy it.'
            Write-Host 'It stays on this PC. Never send it to anybody, also not to Claude.'
            $env:CMC_TOKEN = (Read-Answer 'Paste the key here (it stays hidden) and press Enter' -Hidden).Trim()
            if ($env:CMC_TOKEN.Length -lt 20) { Write-Host 'That is not a key.'; if (-not (Ask-Yes 'Try again?')) { return $false }; continue }
        }
        $env:CMC_DESKTOP = [Environment]::GetFolderPath('Desktop')
        Write-Host 'Looking at the account and 20 days of prices. This takes about a minute ...'
        & $py (Join-Path $Dir 'bot.py') setup $stage $prog $phase $extra | Tee-Object -Variable out | Out-Host
        $code = $LASTEXITCODE
        $env:CMC_TOKEN = ''
        if (Test-Path $key) { icacls $key /inheritance:r /grant:r "$([Security.Principal.WindowsIdentity]::GetCurrent().Name):F" | Out-Null }      # only this Windows user can read it
        $out | Set-Content (Join-Path ([Environment]::GetFolderPath('Desktop')) 'CMC FOR CLAUDE.txt') -Encoding ascii
        if ($code -eq 0) { break }
        if ($code -eq 3) { return $false }
        if ("$out" -match 'the key|The key') { if (Test-Path $key) { Remove-Item $key } }
        if (-not (Ask-Yes 'It did not work. Try again?')) { return $false }
    }
    Update-Night
    $at = Register-Bot
    Write-Host ''
    Write-Host 'DONE. The bot trades by itself, Monday to Friday.' -ForegroundColor Green
    Write-Host "The PC wakes up at $($at -join ' and ') (one of the two is only for the US clock change)."
    Write-Host 'In the evening put the PC to SLEEP, not shut down, and keep it plugged in.'
    Write-Host 'Look at "CMC BOT STATUS" on the desktop. Send Claude the file "CMC FOR CLAUDE" once.'
    return $true
}

if ($MyInvocation.InvocationName -ne '.') {
    try { [void](Start-Setup) } catch { Write-Host "PROBLEM: $($_.Exception.Message)" -ForegroundColor Red; Write-Host 'Send a photo of this window to Claude.' }
}
