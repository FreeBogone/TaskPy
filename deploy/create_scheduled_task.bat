@echo off
setlocal

REM Usage:
REM   create-scheduled-task.bat [TaskName] [RepoPath]
REM Example:
REM   create-scheduled-task.bat "TaskPy Hourly Scheduler" "C:\TaskPy"

set "TASK_NAME=TaskPy Hourly Scheduler"
if not "%~1"=="" set "TASK_NAME=%~1"

set "SCRIPT_DIR=%~dp0"
for %%I in ("%SCRIPT_DIR%..") do set "REPO_DIR=%%~fI"
if not "%~2"=="" set "REPO_DIR=%~2"

set "RUN_BAT=%REPO_DIR%\run.bat"

if not exist "%RUN_BAT%" (
    echo ERROR: run.bat not found at "%RUN_BAT%"
    echo Pass repo path as second argument if needed.
    exit /b 1
)

set "TASK_TR=cmd.exe /c cd /d \"%REPO_DIR%\" ^&^& call \"%RUN_BAT%\""

echo Creating/updating scheduled task...
schtasks /Create ^
  /TN "%TASK_NAME%" ^
  /SC HOURLY ^
  /MO 1 ^
  /ST 00:00 ^
  /TR "%TASK_TR%" ^
  /RU "SYSTEM" ^
  /RL HIGHEST ^
  /F

if errorlevel 1 (
    echo Failed to create scheduled task.
    exit /b 1
)

echo.
echo Scheduled task created/updated successfully:
echo   Name: %TASK_NAME%
echo   Repo: %REPO_DIR%
echo   Command: %TASK_TR%
echo.
schtasks /Query /TN "%TASK_NAME%" /V /FO LIST

endlocal