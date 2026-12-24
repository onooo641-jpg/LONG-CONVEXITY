# Sets up the automatic wake-up: Monday to Friday, shortly before the New York open. Run it again to repair it.
param([switch]$Test, [switch]$Remove)
$ErrorActionPreference = 'Stop'
$Name = 'OpeningDriveNight'
$Night = Join-Path $PSScriptRoot 'night.ps1'
function New-Act($extra) { New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Minimized -File `"$Night`" $extra" }

if ($Remove) { Unregister-ScheduledTask -TaskName "$Name*" -Confirm:$false; Write-Host 'Removed.'; exit }

# let Windows wake up for timers (plugged in and on battery)
foreach ($v in '/SETACVALUEINDEX', '/SETDCVALUEINDEX') { powercfg $v SCHEME_CURRENT SUB_SLEEP RTCWAKE 1 }
powercfg /SETACTIVE SCHEME_CURRENT

if ($Test) {
    $at = (Get-Date).AddMinutes(4)
    $s = New-ScheduledTaskSettingsSet -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
    Register-ScheduledTask -TaskName "${Name}Test" -Action (New-Act '-TestWake') -Trigger (New-ScheduledTaskTrigger -Once -At $at) -Settings $s -Force | Out-Null
    Write-Host "The PC sleeps now and should wake up by itself at $($at.ToString('HH:mm')). Don't touch it until then."
    Start-Sleep -Seconds 8
    Add-Type -AssemblyName System.Windows.Forms
    [void][Windows.Forms.Application]::SetSuspendState('Suspend', $false, $false)
    exit
}

# 09:12 New York is 13:12 UTC in US summer time and 14:12 UTC in winter; night.ps1 ignores the wrong one
$days = 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'
$trg = foreach ($h in 13, 14) {
    $t = [DateTime]::SpecifyKind([DateTime]::UtcNow.Date.AddHours($h).AddMinutes(12), 'Utc').ToLocalTime()
    New-ScheduledTaskTrigger -Weekly -DaysOfWeek $days -At $t
}
$set = New-ScheduledTaskSettingsSet -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 9) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName $Name -Action (New-Act '') -Trigger $trg -Settings $set -Force | Out-Null
Write-Host "Done. The PC wakes up Monday to Friday at $(($trg | ForEach-Object { ([DateTime]$_.StartBoundary).ToString('HH:mm') }) -join ' and ') (one of the two is only for the US clock change)."
Write-Host 'Put it to SLEEP in the evening, not shut down. Keep it plugged in.'
