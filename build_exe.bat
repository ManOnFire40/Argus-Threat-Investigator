@echo off
setlocal
cd /d "%~dp0"
set "APP=Argus Threat Investigator"
set "LOG=%~dp0build_log.txt"
echo Build started > "%LOG%"

REM 1. Make sure the source files are really here (running the bat from inside a zip gives empty or missing files)
for %%F in (argus.py argus.html argus.ico) do (
  if not exist "%%F" (echo ERROR: %%F is missing. Extract the whole zip first, then run this file. & goto :fail)
  if %%~zF==0 (echo ERROR: %%F is empty. Re-extract the zip. & goto :fail)
)

REM 2. Find Python
set "PY="
py -3 --version >nul 2>&1 && set "PY=py -3"
if not defined PY python --version >nul 2>&1 && set "PY=python"
if not defined PY (echo ERROR: Python was not found. Install Python 3.12 from python.org and tick Add Python to PATH. & goto :fail)
echo Using: %PY%

REM 3. Install tools
%PY% -m pip install --upgrade pyinstaller pywebview >> "%LOG%" 2>&1
if errorlevel 1 (echo ERROR: pip install failed. Check your internet or proxy. & goto :fail)

REM 4. Build
%PY% -m PyInstaller --clean --noconfirm --onefile --windowed --name "%APP%" --icon argus.ico --add-data "argus.html;." argus.py >> "%LOG%" 2>&1
if errorlevel 1 (echo ERROR: PyInstaller failed. & goto :fail)

REM 5. Check the result
if not exist "dist\%APP%.exe" (echo ERROR: no exe was produced. Security software may have removed it. & goto :fail)
for %%F in ("dist\%APP%.exe") do echo Built: %%~fF   %%~zF bytes
for %%F in ("dist\%APP%.exe") do if %%~zF LSS 1000000 echo WARNING: the exe is unusually small. Security software may have quarantined it.
echo.
echo Done.
pause
exit /b 0

:fail
echo.
echo Build failed. See build_log.txt in this folder for details.
pause
exit /b 1
