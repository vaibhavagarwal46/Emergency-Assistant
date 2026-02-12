@echo off
REM =================================================================
REM Launcher Script for Emergency Detection System (Windows)
REM =================================================================

REM --- ⚠️ 1. UPDATE THIS PATH! ⚠️ ---
REM --- It must point directly to the python.exe in your virtual environment (venv) ---
SET VENV_PYTHON=C:\Users\HP\OneDrive\Desktop\cmracheck\venv\Scripts\python.exe

REM --- 0. Start Ngrok Client ---
REM Ngrok creates a public tunnel to your Flask server running on port 5000
start "Ngrok Tunnel" ngrok http 5000

REM --- 1. Start stream.py in a new window ---
start "Video Stream Server" %VENV_PYTHON% stream.py

REM --- 2. Start main.py in a new window ---
start "Detection System" %VENV_PYTHON% main.py

echo.
echo =================================================================
echo System Running! 
echo Three windows should be open: Ngrok, Stream, and Detection.
echo The Ngrok window MUST be running for the SMS link to work.
echo =================================================================
pause