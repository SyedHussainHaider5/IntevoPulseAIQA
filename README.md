# Real-time Call QA System

An AI-powered Quality Assurance system that analyzes live call transcripts in real-time to ensure calls meet specified standards including greeting protocols, script adherence, and topic relevance.

## Features

- **Real-time Transcript Processing**: Receives and processes text segments from live calls via API
- **AI-Powered QA Analysis**: Uses Gemini or GPT to analyze call quality against standards
- **Standards Checking**:
  - Greeting verification
  - Script adherence monitoring
  - Topic relevance tracking
- **Automatic Logging**: Writes transcripts and QA results to files
- **RESTful API**: Easy integration with call systems

## Setup

### Prerequisites

**Python 3.11 or later is required.**

If you see "Python was not found" error:
- **Windows**: See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed installation instructions
- Quick install: Download from [python.org](https://www.python.org/downloads/) and make sure to check "Add Python to PATH"
- Or use the automated setup script: `.\setup.ps1` (after installing Python)

### 1. Install Dependencies

**Option A: Automated Setup (Recommended)**
```cmd
setup.bat
```

Or if you prefer PowerShell (may require execution policy change):
```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

**Option B: Manual Setup**
```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Windows CMD:
venv\Scripts\activate.bat
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
# AI Provider (choose one: "gemini" or "openai")
AI_PROVIDER=gemini

# For Gemini
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-pro

# For OpenAI
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4

# Optional: Customize paths
TRANSCRIPT_DIR=transcripts
QA_LOGS_DIR=qa_logs
API_HOST=0.0.0.0
API_PORT=8000
```

### 3. Get API Keys

- **Gemini**: Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
- **OpenAI**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

## Usage

### Start the Server

```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Swagger Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: Visit `http://localhost:8000/docs` to access the interactive Swagger documentation
  - Test all endpoints directly from your browser
  - See request/response schemas
  - Try out the API with example values
  
- **ReDoc**: Visit `http://localhost:8000/redoc` for alternative documentation format

- **OpenAPI JSON**: Access the OpenAPI schema at `http://localhost:8000/openapi.json`

### API Endpoints

#### 1. Start a Call

```bash
POST /api/calls/start
Content-Type: application/json

{
  "call_id": "call_123"
}
```

#### 2. Send Text Segments (Real-time)

```bash
POST /api/calls/text
Content-Type: application/json

{
  "call_id": "call_123",
  "text": "Hello, thank you for calling. How can I help you today?",
  "speaker": "Agent"
}
```

Send this endpoint repeatedly as new text segments arrive from your call system.

#### 3. End a Call

```bash
POST /api/calls/end
Content-Type: application/json

{
  "call_id": "call_123"
}
```

#### 4. Check Call Status

```bash
GET /api/calls/{call_id}/status
```

#### 5. List Active Calls

```bash
GET /api/calls/active
```

### Example Usage with cURL

```bash
# Start a call
curl -X POST http://localhost:8000/api/calls/start \
  -H "Content-Type: application/json" \
  -d '{"call_id": "test_call_001"}'

# Send text segments
curl -X POST http://localhost:8000/api/calls/text \
  -H "Content-Type: application/json" \
  -d '{
    "call_id": "test_call_001",
    "text": "Hello, thank you for calling ABC Company. How can I assist you today?",
    "speaker": "Agent"
  }'

curl -X POST http://localhost:8000/api/calls/text \
  -H "Content-Type: application/json" \
  -d '{
    "call_id": "test_call_001",
    "text": "I would like to inquire about your services.",
    "speaker": "Customer"
  }'

# End the call
curl -X POST http://localhost:8000/api/calls/end \
  -H "Content-Type: application/json" \
  -d '{"call_id": "test_call_001"}'
```

## Output Files

### Transcripts
All call transcripts are saved in the `transcripts/` directory with format:
```
call_{call_id}_{timestamp}.txt
```

### QA Logs
QA analysis results are saved in the `qa_logs/` directory with format:
```
qa_{call_id}_{timestamp}.json
```

## QA Standards Configuration

Edit `config.py` to customize call standards:

```python
CALL_STANDARDS = {
    "greeting_required": True,
    "greeting_keywords": ["hello", "hi", "good morning", ...],
    "script_adherence_required": True,
    "topic_strictness": "high",
    "off_topic_threshold": 0.3,
}
```

## Integration with Call Systems

### Option 1: Direct API Integration
If your call system can send HTTP POST requests, integrate directly with the `/api/calls/text` endpoint.

### Option 2: Webhook Integration
Set up a webhook in your call system that forwards transcript segments to this API.

### Option 3: File Watcher (Future Enhancement)
The system can be extended to watch for transcript files from external systems.

## Project Structure

```
.
├── main.py                 # FastAPI application
├── call_monitor.py         # Call monitoring coordinator
├── qa_agent.py            # AI QA agent
├── transcript_handler.py  # Transcript file management
├── config.py              # Configuration
├── requirements.txt       # Python dependencies
├── transcripts/          # Transcript files (auto-created)
└── qa_logs/             # QA analysis logs (auto-created)
```

## QA Analysis Response Format

Each text segment analysis returns:

```json
{
  "timestamp": "2024-01-01T12:00:00",
  "segment_text": "...",
  "call_id": "call_123",
  "segment_number": 1,
  "greeting_check": {
    "status": "pass",
    "found": true,
    "details": "Professional greeting detected"
  },
  "script_adherence": {
    "status": "pass",
    "score": 95,
    "details": "Following script correctly"
  },
  "topic_relevance": {
    "status": "pass",
    "off_topic_percentage": 5,
    "details": "Staying on topic"
  },
  "overall_status": "pass",
  "recommendations": []
}
```

## Troubleshooting

1. **API Key Errors**: Ensure your `.env` file has the correct API key for your chosen provider
2. **Import Errors**: Make sure all dependencies are installed: `pip install -r requirements.txt`
3. **File Permission Errors**: Ensure the application has write permissions for `transcripts/` and `qa_logs/` directories

## License

MIT License

