"""
Configuration file for Call QA System
"""
import os
from dotenv import load_dotenv

load_dotenv()

# AI Provider Configuration
AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini")  # Options: "gemini" or "openai"

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")

# Gemini Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
# Model names must include "models/" prefix
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.5-flash")  # Updated to current model

# File Paths
TRANSCRIPT_DIR = os.getenv("TRANSCRIPT_DIR", "transcripts")
QA_LOGS_DIR = os.getenv("QA_LOGS_DIR", "qa_logs")

# API Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# Call Standards Configuration - Healthcare Campaign
CALL_STANDARDS = {
    "greeting_required": True,
    "greeting_keywords": [
        "hello", "hi", "good morning", "good afternoon", "good evening", 
        "thank you for calling", "how can I help", "how may I assist",
        "this is", "my name is", "speaking with", "healthcare", "medical"
    ],
    "script_adherence_required": True,
    "topic_strictness": "high",  # Options: "high", "medium", "low"
    "off_topic_threshold": 0.15,  # Healthcare requires strict topic adherence (15% max)
    # Healthcare-specific requirements
    "hipaa_compliance_required": True,
    "patient_privacy_required": True,
    "professional_language_required": True,
    "empathy_required": True,
    "clear_communication_required": True,
    "call_closure_required": True,
}

