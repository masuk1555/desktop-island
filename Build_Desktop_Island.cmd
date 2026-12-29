@echo off
setlocal
cd /d "%~dp0"
echo Desktop Island - Windows builder
echo.
echo Close the old island before building or replacing an existing executable.
echo Keep this window open until BUILD SUCCESSFUL appears.
echo.
python -c "import sys; sys.exit(0 if sys.platform == 'win32' and sys.version_info >= (3, 11) else 1)" >nul 2>&1
if not errorlevel 1 (
    python "%~dp0build_windows.py" %*
    goto finished
)
py -3.12 -c "import sys; assert sys.platform == 'win32'" >nul 2>&1
if not errorlevel 1 (
    py -3.12 "%~dp0build_windows.py" %*
    goto finished
)
echo Python 3.11+ was not detected. Open the same Python environment used for Phase 8,
echo then run this command from there.
pause
exit /b 1
:finished
set "RESULT=%ERRORLEVEL%"
echo.
if "%RESULT%"=="0" (
    echo Build complete. Open the dist folder to find DesktopIsland.exe.
) else (
    echo Build stopped. See the error above or the build_reports folder.
)
pause
exit /b %RESULT%
