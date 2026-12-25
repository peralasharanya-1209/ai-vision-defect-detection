@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3.11 -m venv .venv
  if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo Open http://127.0.0.1:5001 in your browser.
".venv\Scripts\python.exe" app.py
pause
exit /b
:failed
echo Install Python 3.11 with the Python launcher and check your internet connection.
pause
