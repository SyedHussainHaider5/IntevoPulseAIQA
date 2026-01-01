# API Keys and Prompt Configuration Guide

## 📍 Where to Get API Keys

### Option 1: Google Gemini (Recommended - Free tier available)

1. **Go to Google AI Studio:**
   - Visit: https://makersuite.google.com/app/apikey
   - Or: https://aistudio.google.com/app/apikey

2. **Sign in** with your Google account

3. **Create API Key:**
   - Click "Create API Key" or "Get API Key"
   - Select or create a Google Cloud project
   - Copy your API key (it will look like: `AIzaSy...`)

4. **Free Tier:** Gemini offers generous free tier limits

### Option 2: OpenAI GPT

1. **Go to OpenAI Platform:**
   - Visit: https://platform.openai.com/api-keys

2. **Sign in** or create an account

3. **Create API Key:**
   - Click "Create new secret key"
   - Give it a name (e.g., "Call QA System")
   - Copy your API key (it will look like: `sk-...`)
   - ⚠️ **Important:** Save it immediately - you won't see it again!

4. **Billing:** OpenAI requires a paid account with credits

---

## 📝 Where to Put API Keys

### Step 1: Locate the `.env` file
The `.env` file is in the project root directory: `D:\IntevoPulseAI\.env`

### Step 2: Edit the `.env` file
Open `.env` in any text editor and add your API key:

**For Gemini:**
```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your_actual_api_key_here
GEMINI_MODEL=gemini-pro
```

**For OpenAI:**
```env
AI_PROVIDER=openai
OPENAI_API_KEY=your_actual_api_key_here
OPENAI_MODEL=gpt-4
```

### Step 3: Save the file
Save the `.env` file. The server will automatically load it when you restart.

---

## 🤖 Where to Customize the QA Agent Prompt

The QA agent prompt is located in: **`qa_agent.py`**

### File Location:
```
D:\IntevoPulseAI\qa_agent.py
```

### Method to Edit:
Look for the `_create_qa_prompt()` method (around line 42-84)

### Current Prompt Structure:
The prompt includes:
- QA Agent role definition
- Call standards to check (greeting, script, topic)
- JSON response format
- Evaluation guidelines

### How to Customize:

1. **Open `qa_agent.py`** in a text editor

2. **Find the `_create_qa_prompt()` method** (starts around line 42)

3. **Modify the prompt text** to match your specific requirements:
   ```python
   prompt = f"""You are a Call Quality Assurance (QA) Agent...
   
   [Your custom instructions here]
   
   CALL STANDARDS TO CHECK:
   1. GREETING: [Your greeting requirements]
   2. SCRIPT ADHERENCE: [Your script requirements]
   3. TOPIC RELEVANCE: [Your topic requirements]
   
   [Rest of your prompt]
   """
   ```

4. **Save the file** and restart the server

### Example Customizations:

**Add more specific requirements:**
```python
prompt = f"""You are a Call Quality Assurance (QA) Agent for a customer service department.

SPECIFIC REQUIREMENTS:
- Agents must identify themselves by name
- Agents must ask for customer's name and use it during the call
- Agents must confirm understanding before proceeding
- Agents must offer additional assistance before ending the call

CALL STANDARDS TO CHECK:
1. GREETING ({greeting_req}): Must include company name, agent name, and offer assistance
...
"""
```

**Change evaluation criteria:**
```python
# Make it more strict
"Be very strict in evaluation. Any deviation from script should be flagged."

# Make it more lenient
"Be understanding of natural conversation flow. Minor deviations are acceptable."
```

---

## ⚙️ Where to Customize Call Standards

Call standards are configured in: **`config.py`**

### File Location:
```
D:\IntevoPulseAI\config.py
```

### Section to Edit:
Look for `CALL_STANDARDS` dictionary (around line 28-35)

### Current Configuration:
```python
CALL_STANDARDS = {
    "greeting_required": True,
    "greeting_keywords": ["hello", "hi", "good morning", "good afternoon", "good evening", "thank you for calling"],
    "script_adherence_required": True,
    "topic_strictness": "high",  # Options: "high", "medium", "low"
    "off_topic_threshold": 0.3,  # Percentage of off-topic content allowed
}
```

### How to Customize:

1. **Open `config.py`**

2. **Modify the `CALL_STANDARDS` dictionary:**
   ```python
   CALL_STANDARDS = {
       "greeting_required": True,
       "greeting_keywords": [
           "hello", 
           "hi", 
           "good morning", 
           "good afternoon", 
           "good evening", 
           "thank you for calling",
           "welcome to",  # Add your custom keywords
           "how can I help"
       ],
       "script_adherence_required": True,
       "topic_strictness": "high",  # Change to "medium" or "low" for leniency
       "off_topic_threshold": 0.2,  # Reduce to 0.2 (20%) for stricter control
   }
   ```

3. **Save the file** and restart the server

---

## 🔄 After Making Changes

1. **Stop the server** (if running): Press `Ctrl+C` in the terminal

2. **Restart the server:**
   ```powershell
   .\venv\Scripts\Activate.ps1
   python main.py
   ```

---

## 📋 Quick Reference

| What to Change | File | Location |
|---------------|------|----------|
| API Keys | `.env` | Root directory |
| QA Agent Prompt | `qa_agent.py` | `_create_qa_prompt()` method (line ~42) |
| Call Standards | `config.py` | `CALL_STANDARDS` dictionary (line ~28) |
| AI Provider | `.env` | `AI_PROVIDER=gemini` or `openai` |

---

## 💡 Tips

1. **Test your prompt changes** with a sample call in Swagger UI
2. **Start with Gemini** - it's free and works great
3. **Keep your API keys secure** - never commit `.env` to version control
4. **Adjust thresholds** based on your actual call quality data

