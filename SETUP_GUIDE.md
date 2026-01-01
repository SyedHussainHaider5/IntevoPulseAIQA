# Python Setup Guide for Windows

Python is not currently installed on your system. Follow these steps to install Python and set up the Call QA System.

## Option 1: Install Python from python.org (Recommended)

### Step 1: Download Python
1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Click "Download Python 3.x.x" (latest version)
3. The installer will download automatically

### Step 2: Install Python
1. Run the downloaded installer (e.g., `python-3.12.x-amd64.exe`)
2. **IMPORTANT**: Check the box "Add Python to PATH" at the bottom of the installer
3. Click "Install Now"
4. Wait for installation to complete
5. Click "Close" when done

### Step 3: Verify Installation
Open a new PowerShell or Command Prompt window and run:
```powershell
python --version
```

You should see something like: `Python 3.12.x`

## Option 2: Install Python from Microsoft Store

1. Open Microsoft Store
2. Search for "Python 3.12" or "Python 3.11"
3. Click "Install"
4. Wait for installation to complete
5. Open a new terminal and verify:
```powershell
python --version
```

## After Installing Python

### Step 1: Navigate to Project Directory
```powershell
cd D:\IntevoPulseAI
```

### Step 2: Create Virtual Environment (Recommended)
```powershell
python -m venv venv
```

### Step 3: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 4: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 5: Create .env File
Create a `.env` file in the project root with your API keys:
```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your_gemini_api_key_here
```

### Step 6: Start the Server
```powershell
python main.py
```

## Troubleshooting

### If "python" command still doesn't work after installation:

1. **Check if Python is in PATH:**
   - Open "Environment Variables" in Windows Settings
   - Check if Python is in the System PATH
   - If not, add it manually:
     - Add: `C:\Users\YourUsername\AppData\Local\Programs\Python\Python3xx`
     - Add: `C:\Users\YourUsername\AppData\Local\Programs\Python\Python3xx\Scripts`

2. **Restart your terminal** after adding to PATH

3. **Disable Windows Store Python alias** (if needed):
   - Go to Settings > Apps > Advanced app settings > App execution aliases
   - Turn off the Python aliases

### Alternative: Use Full Path
If Python is installed but not in PATH, you can use the full path:
```powershell
C:\Users\YourUsername\AppData\Local\Programs\Python\Python3xx\python.exe --version
```

## Quick Setup Script

After installing Python, you can use the automated setup:

**Windows Batch File (Recommended - No execution policy issues):**
```cmd
setup.bat
```

**PowerShell Script (Alternative):**
```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

**Manual Setup (if scripts don't work):**
```powershell
# Navigate to project
cd D:\IntevoPulseAI

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Create .env file (you'll need to add your API key)
echo "AI_PROVIDER=gemini" > .env
echo "GEMINI_API_KEY=your_key_here" >> .env

# Start server
python main.py
```

## Need Help?

- Python Installation: [https://www.python.org/downloads/](https://www.python.org/downloads/)
- Python Documentation: [https://docs.python.org/](https://docs.python.org/)
- Virtual Environments: [https://docs.python.org/3/tutorial/venv.html](https://docs.python.org/3/tutorial/venv.html)

