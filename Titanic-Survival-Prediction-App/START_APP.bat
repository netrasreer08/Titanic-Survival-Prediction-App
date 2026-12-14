@echo off
setlocal
cd /d "%~dp0"
title Titanic Survival Prediction App

echo ================================================
echo   Titanic Survival Prediction App
echo ================================================
echo.

where py >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=py -3"
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        set "PYTHON=python"
    ) else (
        echo Python was not found.
        echo Please install Python 3.10 or newer from https://www.python.org/downloads/
        echo During installation, enable "Add Python to PATH".
        pause
        exit /b 1
    )
)

if not exist ".venv\Scripts\python.exe" (
    echo Creating the app environment. This happens only once...
    %PYTHON% -m venv .venv
    if errorlevel 1 goto error
)

echo.
echo Checking and installing required packages...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto error
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error

echo.
echo Starting the app... Keep this window open while using the app.
echo Your browser should open automatically.
echo To stop the app, close this window or press Ctrl+C.
echo.
".venv\Scripts\python.exe" -m streamlit run app.py
if errorlevel 1 goto error
exit /b 0

:error
echo.
echo The app could not start. Check the message above and try again.
pause
exit /b 1
