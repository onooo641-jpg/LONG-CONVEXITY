# CHECK.bat opens this. It lets MT5 read the broker's past prices once (it never trades), then starts the bot again.
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'setup.ps1')

function Get-Result([string]$Path) {
    $rows = @(Get-Content $Path | Where-Object { $_ -match '^\d{4}\.\d\d\.\d\d,' } | ForEach-Object { , $_.Split(',') } | Where-Object { $_.Count -ge 15 })
    if (-not $rows.Count) { return @{ Days = 0; Mid = 0.0; Wide = 0 } }
    $s = @($rows | ForEach-Object { [double]::Parse($_[6], $Inv) } | Sort-Object)
    return @{ Days = $s.Count; Mid = $s[[int][Math]::Floor(($s.Count - 1) / 2)]; Wide = @($s | Where-Object { $_ -gt 6 }).Count }
}

function Invoke-Check([int]$Minutes = 25) {
    $ny = Get-Ny; $m = $ny.Hour * 60 + $ny.Minute
    if ($ny.DayOfWeek -notin 'Saturday', 'Sunday' -and $m -ge 500 -and $m -le 980) { throw 'The bot needs MT5 right now. Double-click CHECK again tomorrow morning.' }
    $t = @(Get-Terminals | Where-Object { Test-Path (Join-Path $_.Data 'openingdrive_start.ini') }) | Select-Object -First 1
    if (-not $t) { throw 'The bot is not set up yet. Double-click START first.' }
    $ini = Join-Path $t.Data 'openingdrive_start.ini'; $keep = [IO.File]::ReadAllBytes($ini)
    $h = @{}; foreach ($l in Get-Content $ini -Encoding Unicode) { $k, $v = $l -split '=', 2; $h[$k] = $v }
    if ($h['Expert'] -ne 'OpeningDriveScaled') { throw 'The bot is not set up yet. Double-click START first.' }
    $out = Join-Path $t.Data 'MQL5\Files\past_prices.txt'
    if (Test-Path $out) { Remove-Item $out }
    Write-Host 'Reading past prices. This can take 5 to 20 minutes. MT5 closes and opens by itself. Do not touch it.'
    Close-Terminal $t
    $mq = Join-Path $t.Data 'MQL5\Experts\PastCheck.mq5'; $ex = Join-Path $t.Data 'MQL5\Experts\PastCheck.ex5'
    try {
        Copy-Item (Get-Src 'PastCheck.mq5') $mq -Force
        if (Test-Path $ex) { Remove-Item $ex }
        Start-Process (Join-Path $t.Root 'metaeditor64.exe') -ArgumentList "/compile:`"$mq`"" -Wait
        for ($i = 0; $i -lt 30 -and -not (Test-Path $ex); $i++) { Start-Sleep -Seconds 1 }
        if (-not (Test-Path $ex)) { throw 'The check could not be built.' }
        Start-Robot $t 'PastCheck' $h['Symbol'] ''
        for ($i = 0; $i -lt $Minutes * 20 -and -not (Test-Path $out); $i++) { Start-Sleep -Seconds 3; if (($i % 20) -eq 19) { Write-Host '.' -NoNewline } }
        Write-Host ''
        for ($i = 0; $i -lt 20 -and (Get-Proc $t).Count; $i++) { Start-Sleep -Seconds 1 }
    } finally {
        Close-Terminal $t
        [IO.File]::WriteAllBytes($ini, $keep)                                  # the bot comes back exactly as START left it
        $r = Repair-Bot $t
    }
    if ($r -notin 'running', 'restarted') { Write-Host 'The bot did not come back. Double-click START.' -ForegroundColor Red } else { Write-Host 'The bot is running again.' -ForegroundColor Green }
    $src = if (Test-Path $out) { $out } else { Join-Path $t.Data 'MQL5\Files\past_prices.tmp' }
    if (-not (Test-Path $src)) { throw 'MT5 gave no past prices.' }
    Copy-Item $src (Join-Path ([Environment]::GetFolderPath('Desktop')) 'PAST_PRICES.txt') -Force
    $x = Get-Result $src
    Write-Host "DONE. $($x.Days) past mornings read. Usual spread: $($x.Mid.ToString('0.0', $Inv)) points (4 or less is good). Too wide on $($x.Wide) of them." -ForegroundColor Green
    Write-Host 'Now send Claude the file PAST_PRICES.txt from the desktop.' -ForegroundColor Cyan
}

if ($MyInvocation.InvocationName -ne '.') {
    try { Invoke-Check } catch { Write-Host "STOPPED: $($_.Exception.Message)" -ForegroundColor Red; Write-Host 'Send Claude a photo of this window.' }
}
