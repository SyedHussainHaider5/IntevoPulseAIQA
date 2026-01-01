# Quick Start Guide

## Important: Activate Virtual Environment First!

Before running the application, you **must** activate the virtual environment.

### In PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

### In Command Prompt (CMD):
```cmd
venv\Scripts\activate.bat
```

You'll know it's activated when you see `(venv)` at the beginning of your command prompt.

## Running the Application

### Step 1: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### Step 2: Configure API Keys
Edit the `.env` file and add your API key:
```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your_actual_api_key_here
```

### Step 3: Start the Server
```powershell
python main.py
```

### Step 4: Access Swagger UI
Open your browser and go to:
```
http://localhost:8000/docs
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'fastapi'"
**Solution**: Make sure you've activated the virtual environment first!
```powershell
.\venv\Scripts\Activate.ps1
```

### "Python was not found"
**Solution**: Install Python from https://www.python.org/downloads/ and make sure to check "Add Python to PATH"

### Port Already in Use
If port 8000 is already in use, edit `.env` and change:
```env
API_PORT=8001
```

## Testing the API

Once the server is running, you can:
1. Use the Swagger UI at http://localhost:8000/docs to test endpoints
2. Run the test client: `python test_client.py` (in another terminal)
3. Use curl or Postman to send requests

## Stopping the Server

Press `Ctrl+C` in the terminal where the server is running.

