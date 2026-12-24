@echo off
rem Local LLM launcher. This file is the permanent door: it clean-starts
rem LM Studio, runs the updater (which may point it at a newer version
rem folder beside this one), starts the app from the newest good version,
rem and opens it in your browser. Everything opens minimized except the
rem app page itself. If a version ever fails to start, it marks it broken
rem and starts the restore point (the previous version) by itself.
if not "%~1"=="min" (start "" /min cmd /c "%~f0" min & exit)
setlocal EnableDelayedExpansion
rem Beginner preflight: if Python or LM Studio is missing, SAY SO in plain
rem words (a popup) instead of failing silently.
set "PYCMD="
where py >nul 2>&1 && set "PYCMD=py"
if not defined PYCMD python --version >nul 2>&1 && set "PYCMD=python"
if not defined PYCMD (
  powershell -NoProfile -Command "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.MessageBox]::Show('Python was not found on this PC.' + [Environment]::NewLine + [Environment]::NewLine + 'Install it free from python.org. During the install, tick the box that says Add python.exe to PATH. Then double-click run.bat again.', 'Local LLM - one thing missing')"
  exit
)
rem Find LM Studio wherever it was installed.
set "LMS=%LOCALAPPDATA%\Programs\LM Studio\LM Studio.exe"
if not exist "%LMS%" set "LMS=%ProgramFiles%\LM Studio\LM Studio.exe"
if not exist "%LMS%" for /f "skip=2 tokens=2,*" %%a in ('reg query "HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\LM Studio.exe" /ve 2^>nul') do set "LMS=%%b"
if not exist "%LMS%" for /f "skip=2 tokens=2,*" %%a in ('reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\LM Studio.exe" /ve 2^>nul') do set "LMS=%%b"
if not exist "%LMS%" (
  powershell -NoProfile -Command "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.MessageBox]::Show('LM Studio was not found on this PC.' + [Environment]::NewLine + [Environment]::NewLine + 'Install it free from lmstudio.ai and open it once. Then double-click run.bat again.', 'Local LLM - one thing missing')"
  exit
)
taskkill /F /IM "LM Studio.exe" >nul 2>&1
taskkill /F /IM "llama-server.exe" >nul 2>&1
rem Wait only until the processes are really gone (usually under a
rem second) instead of sleeping a fixed 3 seconds.
powershell -NoProfile -Command "for($i=0;$i -lt 20;$i++){ if(-not (Get-Process 'LM Studio','llama-server' -ErrorAction SilentlyContinue)){break}; Start-Sleep -Milliseconds 250 }" >nul 2>&1
rem Auto-update: run the active version's updater. It checks for a newer
rem version, verifies every file, and points local-llm-latest.txt at it.
set "UPD=%~dp0"
if exist "%~dp0..\local-llm-latest.txt" (
  set /p LNAME=<"%~dp0..\local-llm-latest.txt"
  if exist "%~dp0..\!LNAME!\updater.py" set "UPD=%~dp0..\!LNAME!\"
)
"%PYCMD%" "%UPD%updater.py" "%~dp0" >nul 2>&1
rem Resolve the folder to run: the pointer's folder, if it is whole.
set "TARGET=%~dp0"
if exist "%~dp0..\local-llm-latest.txt" (
  set /p LNAME=<"%~dp0..\local-llm-latest.txt"
  if exist "%~dp0..\!LNAME!\app.py" if not exist "%~dp0..\!LNAME!\broken.txt" set "TARGET=%~dp0..\!LNAME!\"
)
start "" /min "%LMS%"
rem Wait until LM Studio's window process is up, then a short
rem settle — polling instead of a fixed 6-second sleep, so the
rem launch is as fast as the PC allows.
powershell -NoProfile -Command "for($i=0;$i -lt 40;$i++){ if(Get-Process 'LM Studio' -ErrorAction SilentlyContinue){break}; Start-Sleep -Milliseconds 250 }; Start-Sleep -Milliseconds 1000" >nul 2>&1
if exist "%USERPROFILE%\.lmstudio\bin\lms.exe" "%USERPROFILE%\.lmstudio\bin\lms.exe" server start >nul 2>&1
call :launch "%TARGET%"
if "%POLLOK%"=="1" goto opened
set "FB=%~dp0"
if exist "%~dp0..\local-llm-restore.txt" (
  set /p RNAME=<"%~dp0..\local-llm-restore.txt"
  if exist "%~dp0..\!RNAME!\app.py" set "FB=%~dp0..\!RNAME!\"
)
if /i not "%TARGET%"=="!FB!" (
  echo broken>"%TARGET%broken.txt"
  call :launch "!FB!"
)
:opened
if exist "%~dp0close-app-tab.ps1" powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%~dp0close-app-tab.ps1" >nul 2>&1
start "" /min powershell -NoProfile -WindowStyle Hidden -Command "try { Start-Process chrome 'http://127.0.0.1:8765' } catch { Start-Process 'http://127.0.0.1:8765' }"
exit
:launch
start "" /min cmd /c "cd /d %~1 && title Local LLM server && %PYCMD% app.py"
powershell -NoProfile -Command "$ok=$false; for($i=0;$i -lt 40;$i++){ try{ $c=New-Object Net.Sockets.TcpClient; $c.Connect('127.0.0.1',8765); $c.Close(); $ok=$true; break } catch { Start-Sleep -Milliseconds 500 } }; if($ok){exit 0}else{exit 1}"
if errorlevel 1 (set "POLLOK=0") else (set "POLLOK=1")
goto :eof
