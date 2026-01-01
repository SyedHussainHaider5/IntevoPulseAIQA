"""
Call Monitor - Coordinates transcript handling and QA analysis
"""
import logging
from typing import Dict, Optional
from datetime import datetime
from qa_agent import QAAgent
from transcript_handler import TranscriptHandler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CallMonitor:
    """Monitors and analyzes calls in real-time"""
    
    def __init__(self):
        self.qa_agent = QAAgent()
        self.transcript_handler = TranscriptHandler()
        self.active_calls: Dict[str, dict] = {}
        self.segment_buffer: Dict[str, list] = {}  # Buffer segments for analysis
        
    def start_call(self, call_id: str) -> Dict:
        """Start monitoring a new call"""
        if call_id in self.active_calls:
            logger.warning(f"Call {call_id} already active")
            return {"status": "error", "message": "Call already active"}
        
        # Initialize transcript file
        transcript_file = self.transcript_handler.start_call(call_id)
        
        # Initialize call tracking
        self.active_calls[call_id] = {
            "start_time": datetime.now().isoformat(),
            "transcript_file": transcript_file,
            "segment_count": 0,
            "last_analysis_time": None
        }
        self.segment_buffer[call_id] = []
        
        logger.info(f"Started monitoring call: {call_id}")
        return {
            "status": "success",
            "call_id": call_id,
            "transcript_file": transcript_file,
            "start_time": self.active_calls[call_id]["start_time"]
        }
    
    async def process_text_segment(self, call_id: str, text: str, speaker: str = "Agent") -> Dict:
        """Process a text segment: log it and analyze it"""
        if call_id not in self.active_calls:
            return {"status": "error", "message": f"Call {call_id} not found. Start call first."}
        
        # Write to transcript
        success = await self.transcript_handler.append_transcript(text, speaker)
        if not success:
            return {"status": "error", "message": "Failed to write transcript"}
        
        # Update call info
        self.active_calls[call_id]["segment_count"] += 1
        segment_number = self.active_calls[call_id]["segment_count"]
        
        # Buffer the segment
        self.segment_buffer[call_id].append({
            "text": text,
            "speaker": speaker,
            "segment_number": segment_number,
            "timestamp": datetime.now().isoformat()
        })
        
        # Analyze the segment (you can adjust this to analyze every N segments or based on length)
        analysis_result = await self._analyze_segment(call_id, text, segment_number)
        
        # Log QA result
        await self.transcript_handler.log_qa_result(analysis_result)
        
        self.active_calls[call_id]["last_analysis_time"] = datetime.now().isoformat()
        
        return {
            "status": "success",
            "call_id": call_id,
            "segment_number": segment_number,
            "transcript_written": success,
            "qa_analysis": analysis_result
        }
    
    def process_text_segment_sync(self, call_id: str, text: str, speaker: str = "Agent") -> Dict:
        """Synchronous version of process_text_segment"""
        if call_id not in self.active_calls:
            return {"status": "error", "message": f"Call {call_id} not found. Start call first."}
        
        # Write to transcript
        success = self.transcript_handler.append_transcript_sync(text, speaker)
        if not success:
            return {"status": "error", "message": "Failed to write transcript"}
        
        # Update call info
        self.active_calls[call_id]["segment_count"] += 1
        segment_number = self.active_calls[call_id]["segment_count"]
        
        # Buffer the segment
        self.segment_buffer[call_id].append({
            "text": text,
            "speaker": speaker,
            "segment_number": segment_number,
            "timestamp": datetime.now().isoformat()
        })
        
        # Analyze the segment
        analysis_result = self._analyze_segment_sync(call_id, text, segment_number)
        
        # Log QA result
        self.transcript_handler.log_qa_result_sync(analysis_result)
        
        self.active_calls[call_id]["last_analysis_time"] = datetime.now().isoformat()
        
        return {
            "status": "success",
            "call_id": call_id,
            "segment_number": segment_number,
            "transcript_written": success,
            "qa_analysis": analysis_result
        }
    
    async def _analyze_segment(self, call_id: str, text: str, segment_number: int) -> Dict:
        """Analyze a segment using QA agent"""
        try:
            # Get recent context (last few segments) for better analysis
            recent_segments = self.segment_buffer[call_id][-5:]  # Last 5 segments
            context_text = "\n".join([f"{s['speaker']}: {s['text']}" for s in recent_segments])
            
            result = self.qa_agent.analyze_segment(context_text, call_id, segment_number)
            return result
        except Exception as e:
            logger.error(f"Error in segment analysis: {e}")
            return {
                "status": "error",
                "message": str(e),
                "call_id": call_id,
                "segment_number": segment_number
            }
    
    def _analyze_segment_sync(self, call_id: str, text: str, segment_number: int) -> Dict:
        """Synchronous version of analyze_segment"""
        try:
            recent_segments = self.segment_buffer[call_id][-5:]
            context_text = "\n".join([f"{s['speaker']}: {s['text']}" for s in recent_segments])
            
            result = self.qa_agent.analyze_segment(context_text, call_id, segment_number)
            return result
        except Exception as e:
            logger.error(f"Error in segment analysis: {e}")
            return {
                "status": "error",
                "message": str(e),
                "call_id": call_id,
                "segment_number": segment_number
            }
    
    async def end_call(self, call_id: str) -> Dict:
        """End call monitoring and generate final summary"""
        if call_id not in self.active_calls:
            return {"status": "error", "message": f"Call {call_id} not found"}
        
        # Get full transcript
        full_transcript = self.transcript_handler.get_full_transcript()
        
        # Final QA analysis
        final_summary = None
        if full_transcript:
            final_summary = self.qa_agent.analyze_full_transcript(full_transcript, call_id)
            await self.transcript_handler.log_qa_result(final_summary)
        
        # Close transcript file
        transcript_file = self.transcript_handler.end_call()
        
        # Clean up
        call_info = self.active_calls.pop(call_id, {})
        self.segment_buffer.pop(call_id, None)
        
        logger.info(f"Ended monitoring call: {call_id}")
        
        return {
            "status": "success",
            "call_id": call_id,
            "transcript_file": transcript_file,
            "final_summary": final_summary,
            "call_duration": call_info.get("start_time"),
            "total_segments": call_info.get("segment_count", 0)
        }
    
    def get_call_status(self, call_id: str) -> Optional[Dict]:
        """Get current status of a call"""
        if call_id not in self.active_calls:
            return None
        
        return self.active_calls[call_id].copy()
    
    def list_active_calls(self) -> list:
        """List all active calls"""
        return list(self.active_calls.keys())

