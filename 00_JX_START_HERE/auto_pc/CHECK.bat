@echo off
title Past prices check
if not exist "%~dp0check.ps1" (
  echo Please unpack the ZIP first: right-click it, Extract All, then open the new folder and double-click CHECK.
  pause
  exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0check.ps1"
pause
