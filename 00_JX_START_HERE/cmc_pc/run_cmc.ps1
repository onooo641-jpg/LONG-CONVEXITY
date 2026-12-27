# Windows starts this before the New York open: runs the CMC bot for tonight, then lets the PC sleep if nobody uses it.
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'night.ps1')
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Add-Native
Set-Awake $true
for ($i = 0; $i -lt 6; $i++) {                               # after waking up the internet needs a moment; this also keeps the site's certificate known to Windows
    try { [void](Invoke-WebRequest 'https://trader-api.match-trader.com/' -UseBasicParsing -TimeoutSec 10); break } catch { if ($_.Exception.Response) { break }; Start-Sleep -Seconds 5 }
}
& (Join-Path $PSScriptRoot 'python\python.exe') (Join-Path $PSScriptRoot 'bot.py') run
Say "CMC bot ended with code $LASTEXITCODE"
Start-Sleep -Seconds 5
Enter-Sleep
