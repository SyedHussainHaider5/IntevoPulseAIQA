"""
Real-time Transcript Handler and Logger
"""
import os
import json
import logging
from datetime import datetime
from typing import Optional
import aiofiles
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TranscriptHandler:
    """Handles real-time transcript writing and management"""
    
    def __init__(self, transcript_dir: str = "transcripts", qa_logs_dir: str = "qa_logs"):
        self.transcript_dir = Path(transcript_dir)
        self.qa_logs_dir = Path(qa_logs_dir)
        
        # Create directories if they don't exist
        self.transcript_dir.mkdir(exist_ok=True)
        self.qa_logs_dir.mkdir(exist_ok=True)
        
        self.current_call_id: Optional[str] = None
        self.transcript_file: Optional[str] = None
        
    def start_call(self, call_id: str) -> str:
        """Initialize a new call transcript file"""
        self.current_call_id = call_id
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"call_{call_id}_{timestamp}.txt"
        self.transcript_file = self.transcript_dir / filename
        
        # Write initial header
        header = f"=== CALL TRANSCRIPT ===\nCall ID: {call_id}\nStart Time: {datetime.now().isoformat()}\n{'='*50}\n\n"
        
        with open(self.transcript_file, 'w', encoding='utf-8') as f:
            f.write(header)
        
        logger.info(f"Started transcript file: {self.transcript_file}")
        return str(self.transcript_file)
    
    async def append_transcript(self, text: str, speaker: str = "Agent", timestamp: Optional[str] = None) -> bool:
        """Append text to the transcript file asynchronously"""
        if not self.transcript_file or not self.current_call_id:
            logger.warning("No active call. Call start_call() first.")
            return False
        
        if not timestamp:
            timestamp = datetime.now().isoformat()
        
        # Format: [Timestamp] Speaker: Text
        formatted_text = f"[{timestamp}] {speaker}: {text}\n"
        
        try:
            async with aiofiles.open(self.transcript_file, 'a', encoding='utf-8') as f:
                await f.write(formatted_text)
            return True
        except Exception as e:
            logger.error(f"Error writing transcript: {e}")
            return False
    
    def append_transcript_sync(self, text: str, speaker: str = "Agent", timestamp: Optional[str] = None) -> bool:
        """Append text to the transcript file synchronously"""
        if not self.transcript_file or not self.current_call_id:
            logger.warning("No active call. Call start_call() first.")
            return False
        
        if not timestamp:
            timestamp = datetime.now().isoformat()
        
        formatted_text = f"[{timestamp}] {speaker}: {text}\n"
        
        try:
            with open(self.transcript_file, 'a', encoding='utf-8') as f:
                f.write(formatted_text)
            return True
        except Exception as e:
            logger.error(f"Error writing transcript: {e}")
            return False
    
    def end_call(self) -> Optional[str]:
        """Finalize the call transcript"""
        if not self.transcript_file:
            return None
        
        footer = f"\n{'='*50}\nEnd Time: {datetime.now().isoformat()}\n=== END OF TRANSCRIPT ===\n"
        
        try:
            with open(self.transcript_file, 'a', encoding='utf-8') as f:
                f.write(footer)
            
            file_path = str(self.transcript_file)
            self.transcript_file = None
            self.current_call_id = None
            
            logger.info(f"Ended transcript file: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Error ending call transcript: {e}")
            return None
    
    def get_full_transcript(self) -> Optional[str]:
        """Read the full transcript for the current call"""
        if not self.transcript_file or not self.transcript_file.exists():
            return None
        
        try:
            with open(self.transcript_file, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error reading transcript: {e}")
            return None
    
    async def log_qa_result(self, qa_result: dict) -> bool:
        """Log QA analysis result to a JSON file"""
        if not self.current_call_id:
            logger.warning("No active call for QA logging")
            return False
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        qa_filename = f"qa_{self.current_call_id}_{timestamp}.json"
        qa_file = self.qa_logs_dir / qa_filename
        
        try:
            async with aiofiles.open(qa_file, 'w', encoding='utf-8') as f:
                await f.write(json.dumps(qa_result, indent=2, ensure_ascii=False))
            logger.info(f"QA result logged: {qa_file}")
            return True
        except Exception as e:
            logger.error(f"Error logging QA result: {e}")
            return False
    
    def log_qa_result_sync(self, qa_result: dict) -> bool:
        """Log QA analysis result synchronously"""
        if not self.current_call_id:
            logger.warning("No active call for QA logging")
            return False
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        qa_filename = f"qa_{self.current_call_id}_{timestamp}.json"
        qa_file = self.qa_logs_dir / qa_filename
        
        try:
            with open(qa_file, 'w', encoding='utf-8') as f:
                json.dump(qa_result, f, indent=2, ensure_ascii=False)
            logger.info(f"QA result logged: {qa_file}")
            return True
        except Exception as e:
            logger.error(f"Error logging QA result: {e}")
            return False

