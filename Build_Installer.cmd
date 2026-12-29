@echo off
setlocal
cd /d "%~dp0"
echo Desktop Island - single EXE installer builder
echo.
echo Exit the previous island and install Inno Setup on your build PC first.
echo This will build and check the Windows app, then compile one setup file.
echo.
python -c "import sys; sys.exit(0 if sys.platform == 'win32' and sys.version_info >= (3, 11) else 1)" >nul 2>&1
if not errorlevel 1 (
    python "%~dp0build_installer.py" %*
    goto finished
)
py -3.12 -c "import sys; assert sys.platform == 'win32'" >nul 2>&1
if not errorlevel 1 (
    py -3.12 "%~dp0build_installer.py" %*
    goto finished
)
echo Activate the Python environment that ran Phase 8, then run this builder.
pause
exit /b 1
:finished
set "RESULT=%ERRORLEVEL%"
echo.
if "%RESULT%"=="0" (
    echo Your single installer is at release\DesktopIslandSetup.exe.
) else (
    echo Installer build stopped. See the error above and build_reports.
)
pause
exit /b %RESULT%
