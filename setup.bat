@echo off
REM Batch Setup Script for Call QA System
REM This script doesn't require PowerShell execution policy changes

echo ========================================
echo Call QA System - Setup Script
echo ========================================
echo.

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found!
    echo.
    echo Please install Python first:
    echo 1. Go to https://www.python.org/downloads/
    echo 2. Download and install Python 3.11 or later
    echo 3. Make sure to check 'Add Python to PATH' during installation
    echo 4. Restart your terminal and run this script again
    pause
    exit /b 1
)

python --version
echo [OK] Python found
echo.

REM Check if pip is available
echo Checking pip...
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] pip not found. Installing pip...
    python -m ensurepip --upgrade
)
echo [OK] pip found
echo.

REM Create virtual environment
echo Creating virtual environment...
if exist "venv" (
    echo [OK] Virtual environment already exists
) else (
    python -m venv venv
    echo [OK] Virtual environment created
)
echo.

REM Activate virtual environment and continue setup
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo [OK] Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip --quiet
echo [OK] pip upgraded
echo.

REM Install dependencies
echo Installing dependencies...
if exist "requirements.txt" (
    pip install -r requirements.txt
    echo [OK] Dependencies installed
) else (
    echo [ERROR] requirements.txt not found!
    pause
    exit /b 1
)
echo.

REM Check if .env file exists
echo Checking .env file...
if exist ".env" (
    echo [OK] .env file exists
) else (
    echo [INFO] .env file not found. Creating template...
    (
        echo AI_PROVIDER=gemini
        echo GEMINI_API_KEY=your_gemini_api_key_here
        echo GEMINI_MODEL=gemini-pro
        echo.
        echo # OpenAI Configuration (if using OpenAI instead^)
        echo # OPENAI_API_KEY=your_openai_api_key_here
        echo # OPENAI_MODEL=gpt-4
        echo.
        echo TRANSCRIPT_DIR=transcripts
        echo QA_LOGS_DIR=qa_logs
        echo API_HOST=0.0.0.0
        echo API_PORT=8000
    ) > .env
    echo [OK] .env template created
    echo [WARNING] Please edit .env file and add your API keys!
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file and add your API keys
echo 2. Run: python main.py
echo 3. Open browser to: http://localhost:8000/docs
echo.
pause

