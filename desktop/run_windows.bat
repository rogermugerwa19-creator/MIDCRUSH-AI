@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo MIDCRUSH AI has not been set up yet.
    echo Running the installer...
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0install_windows.ps1"
    if errorlevel 1 (
        echo.
        echo Setup failed. Read the error above, then run install_windows.ps1 again.
        pause
        exit /b 1
    )
)

".venv\Scripts\python.exe" "main.py"
if errorlevel 1 (
    echo.
    echo MIDCRUSH AI closed with an error. Keep this window open to read the message.
    pause
)
endlocal
