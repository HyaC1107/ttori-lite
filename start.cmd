@echo off
setlocal
set "PYTHONUTF8=1"
cd /d "%~dp0"
set "mode="
if "%~1"=="" if exist "..\my-ttori\.ttori.json" (
  choice /M "Update my-ttori"
  if errorlevel 2 exit /b 0
  set "mode=--update"
)
where uv >nul 2>&1
if not errorlevel 1 (
  uv run --no-project ttori.py %mode% %*
) else (
  python ttori.py %mode% %*
)
if errorlevel 1 (
  echo See the message above. Requires Python 3.10+ or uv.
  pause
  exit /b 1
)
pause
