@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  python -m venv .venv
  if errorlevel 1 goto fail
)
.venv\Scripts\python.exe -m pip install --upgrade pip
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
if not exist backend\.env copy backend\.env.example backend\.env >nul
.venv\Scripts\python.exe -m ml.train
if errorlevel 1 goto fail
echo.
echo Setup complete. Open backend\.env to configure Gemini, then run start-windows.bat.
pause
exit /b 0
:fail
echo Setup failed. Check Python 3.11 or 3.12, your internet connection, and the error above.
pause
exit /b 1
