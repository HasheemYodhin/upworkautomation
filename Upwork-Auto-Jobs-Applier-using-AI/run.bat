@echo off
REM Batch script to run main.py with the virtual environment
REM Usage: run.bat

cd /d "%~dp0"
if exist "venv\Scripts\python.exe" (
    echo Running main.py with virtual environment Python...
    venv\Scripts\python.exe main.py
) else (
    echo Error: Virtual environment not found
    echo Please make sure you have activated the virtual environment or installed dependencies.
    exit /b 1
)

