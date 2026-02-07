@echo off
REM Hospital Management System - Backend Setup and Run Script for Windows

echo.
echo ============================================
echo Hospital Management System - Backend Setup
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org/
    pause
    exit /b 1
)

echo Python is installed. Checking Python version...
python --version

echo.
echo Step 1: Installing dependencies...
echo.
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Step 2: Dependencies installed successfully!
echo.
echo Step 3: Starting Flask development server...
echo.
echo ============================================
echo Backend API running at: http://localhost:5000
echo Health check: http://localhost:5000/api/health
echo ============================================
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
