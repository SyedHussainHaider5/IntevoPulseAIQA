# PowerShell Setup Script for Call QA System
# Run this script after installing Python

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Call QA System - Setup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python first:" -ForegroundColor Yellow
    Write-Host "1. Go to https://www.python.org/downloads/" -ForegroundColor White
    Write-Host "2. Download and install Python 3.11 or later" -ForegroundColor White
    Write-Host "3. Make sure to check 'Add Python to PATH' during installation" -ForegroundColor White
    Write-Host "4. Restart your terminal and run this script again" -ForegroundColor White
    exit 1
}

Write-Host ""

# Check if pip is available
Write-Host "Checking pip..." -ForegroundColor Yellow
try {
    $pipVersion = python -m pip --version 2>&1
    Write-Host "✓ pip found" -ForegroundColor Green
} catch {
    Write-Host "✗ pip not found!" -ForegroundColor Red
    Write-Host "Installing pip..." -ForegroundColor Yellow
    python -m ensurepip --upgrade
}

Write-Host ""

# Create virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
} else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}

Write-Host ""

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
if ($PSVersionTable.PSVersion.Major -ge 6) {
    & .\venv\Scripts\Activate.ps1
} else {
    # For older PowerShell versions
    & .\venv\Scripts\activate.bat
}
Write-Host "✓ Virtual environment activated" -ForegroundColor Green

Write-Host ""

# Upgrade pip
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "✓ pip upgraded" -ForegroundColor Green

Write-Host ""

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
if (Test-Path "requirements.txt") {
    pip install -r requirements.txt
    Write-Host "✓ Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "✗ requirements.txt not found!" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check if .env file exists
Write-Host "Checking .env file..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "✓ .env file exists" -ForegroundColor Green
} else {
    Write-Host "⚠ .env file not found. Creating template..." -ForegroundColor Yellow
    @"
AI_PROVIDER=gemini
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-pro

# OpenAI Configuration (if using OpenAI instead)
# OPENAI_API_KEY=your_openai_api_key_here
# OPENAI_MODEL=gpt-4

TRANSCRIPT_DIR=transcripts
QA_LOGS_DIR=qa_logs
API_HOST=0.0.0.0
API_PORT=8000
"@ | Out-File -FilePath ".env" -Encoding UTF8
    Write-Host "✓ .env template created" -ForegroundColor Green
    Write-Host "⚠ Please edit .env file and add your API keys!" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Edit .env file and add your API keys" -ForegroundColor White
Write-Host "2. Run: python main.py" -ForegroundColor White
Write-Host "3. Open browser to: http://localhost:8000/docs" -ForegroundColor White
Write-Host ""

