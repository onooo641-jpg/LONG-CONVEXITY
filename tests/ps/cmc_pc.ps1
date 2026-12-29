# START of CmcBot.zip on a real Windows, against the stand-in on the same PC (docs/PREREG_CMCBOT_20261227.md, test C)
param([string]$Kit, [string]$Tests)
$ErrorActionPreference = 'Stop'
function Check([string]$w, [bool]$ok) { if (-not $ok) { throw "FAILED: $w" }; Write-Host "ok  $w" }
$token = 'test-' + [guid]::NewGuid().ToString('N')
$fakeLog = Join-Path $env:RUNNER_TEMP 'fake.txt'
$fake = Start-Process python -ArgumentList "`"$Tests\cmc_http.py`" 8765 $token" -PassThru -NoNewWindow -RedirectStandardOutput $fakeLog -RedirectStandardError "$fakeLog.err"
$env:CMC_TEST_BASE = 'http://127.0.0.1:8765'
Start-Sleep -Seconds 5
# an old FundingPips bot that does not know the CMC bot
$old = Join-Path $env:RUNNER_TEMP 'old bot'; New-Item -ItemType Directory $old | Out-Null; 'old' | Set-Content "$old\night.ps1"
Register-ScheduledTask -TaskName 'OpeningDriveNight' -Action (New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -File `"$old\night.ps1`"") -Trigger (New-ScheduledTaskTrigger -Once -At (Get-Date).AddDays(1)) | Out-Null

. (Join-Path $Kit 'start_cmc.ps1')
Write-Host "expected python hash $PySha"
$Answers = @('N', 'N', ('x' * 40), 'Y', $token)              # Direct; challenge; a wrong key; try again; the right key
Check 'setup finished' (Start-Setup)
Check 'answers used up' (-not "$Answers".Trim())
$cfg = Get-Content "$Dir\cmc_config.json" -Raw | ConvertFrom-Json
Check 'stage and size' ($cfg.stage -eq 'challenge' -and $cfg.size -eq 10000 -and $cfg.programme -eq 'direct')
Start-Sleep -Seconds 61                                      # CMC counts requests per minute
$Answers = @('Y', 'Y', 'N', 'Y', 'Y')                        # START again: the saved key; Classic; challenge; phase 2; no minimum days
Check 'setup again as Classic' (Start-Setup)
$cfg = Get-Content "$Dir\cmc_config.json" -Raw | ConvertFrom-Json
Check 'answers used up again' (-not "$Answers".Trim())
Check 'no minimum days' ($cfg.nodays -eq $true)
Check 'Classic, phase 2' ($cfg.programme -eq 'classic' -and $cfg.size -eq 10000 -and (Get-Content "$Dir\cmc_state.json" -Raw | ConvertFrom-Json).phase.n -eq 2)
Check 'phase on the desktop' ((Get-Content "$([Environment]::GetFolderPath('Desktop'))\CMC BOT STATUS.txt" -Raw) -match 'phase 2 of 2')
Start-Sleep -Seconds 61
$Answers = @('Y', 'N', 'N')                                  # and back to Direct
Check 'setup again as Direct' (Start-Setup)
$cfg = Get-Content "$Dir\cmc_config.json" -Raw | ConvertFrom-Json
Check 'minimum days again' ($cfg.nodays -eq $false)
Check 'Direct again' ($cfg.programme -eq 'direct' -and -not (Get-Content "$Dir\cmc_state.json" -Raw | ConvertFrom-Json).phase)
$desk = [Environment]::GetFolderPath('Desktop')
$say = Get-Content "$desk\CMC FOR CLAUDE.txt" -Raw; Write-Host $say
Check 'no key in the file for Claude' ($say -notmatch $token -and $say -match 'NDAQ100.cmc' -and $say -match 'median_range: 400')
Check 'old bot updated' ((Get-Content "$old\night.ps1" -Raw) -match 'run_cmc')
Unregister-ScheduledTask OpeningDriveNight -Confirm:$false
$t = Get-ScheduledTask CmcBotNight; Check 'wake-up task' ($t.Triggers.Count -eq 2 -and $t.Settings.WakeToRun)
Check 'guard task' ((Get-ScheduledTask CmcBotGuard).Triggers[0].Repetition.Interval -eq 'PT10M' -and -not (Get-ScheduledTask CmcBotGuard).Settings.WakeToRun)

Add-Content "$Dir\night.ps1" "`nfunction Enter-Sleep { Say 'would sleep now' }"        # this machine must not sleep
$run = Start-Process powershell -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$Dir\run_cmc.ps1`"" -PassThru -NoNewWindow -RedirectStandardOutput "$env:RUNNER_TEMP\run.txt" -RedirectStandardError "$env:RUNNER_TEMP\run.err"
Start-Sleep -Seconds 45
. (Join-Path $Kit 'night.ps1')
Get-Content "$env:RUNNER_TEMP\run.txt", "$env:RUNNER_TEMP\run.err"
Get-CimInstance Win32_Process | Where-Object { "$($_.CommandLine)" -match 'cmc|bot' } | ForEach-Object { "$($_.ProcessId) $($_.CommandLine)" }
Check 'the other bot sees it running' (Test-OtherBot)
& "$Dir\python\python.exe" "$Dir\bot.py" guard
Check 'a second bot steps back' ($LASTEXITCODE -eq 0)
Check 'finished' ($run.WaitForExit(420000))
Get-Content "$Dir\cmc_journal.csv"; Get-Content "$desk\CMC BOT STATUS.txt"
$j = Get-Content "$Dir\cmc_journal.csv" -Raw
Check 'one trade with its stop' (([regex]::Matches($j, 'entry,ok')).Count -eq 1 -and $j -match 'stop 25010' -and $j -match 'STOP_LOSS')
Check 'status file' ((Get-Content "$desk\CMC BOT STATUS.txt" -Raw) -match 'Trades so far: 1')
Check 'went on to sleep' ((Get-Content "$Dir\night_log.txt" -Raw) -match 'would sleep now')
$bad = @(Get-ChildItem $Dir -File | Where-Object { $_.Name -ne 'cmc_key.txt' } | Where-Object { [IO.File]::ReadAllText($_.FullName).Contains($token) } | ForEach-Object { $_.Name })
Write-Host "files with the key: $($bad -join ', ')"
Check 'key in no other file' ($bad.Count -eq 0)
Check 'the search does find it' ([IO.File]::ReadAllText("$Dir\cmc_key.txt").Contains($token))
Get-Content $fakeLog, "$fakeLog.err" | Select-Object -Last 20
Stop-Process -Id $fake.Id
Unregister-ScheduledTask CmcBot* -Confirm:$false
Write-Host 'ALL OK'
