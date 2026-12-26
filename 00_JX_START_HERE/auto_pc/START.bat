@echo off
title OpeningDrive bot
if not exist "%~dp0setup.ps1" (
  echo Please unpack the ZIP first: right-click it, Extract All, then open the new folder and double-click START.
  pause
  exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup.ps1"
pause
