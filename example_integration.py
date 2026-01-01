"""
Example integration script showing how to connect a call system to the QA API
This is a template that can be adapted for your specific call system
"""
import requests
import time
from typing import Optional

class CallSystemIntegration:
    """Example class showing how to integrate a call system with the QA API"""
    
    def __init__(self, api_base_url: str = "http://localhost:8000"):
        self.api_base_url = api_base_url
        self.current_call_id: Optional[str] = None
    
    def start_call(self, call_id: str) -> bool:
        """Start a new call session"""
        try:
            response = requests.post(
                f"{self.api_base_url}/api/calls/start",
                json={"call_id": call_id},
                timeout=5
            )
            if response.status_code == 200:
                self.current_call_id = call_id
                print(f"Call {call_id} started successfully")
                return True
            else:
                print(f"Failed to start call: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"Error starting call: {e}")
            return False
    
    def send_transcript_segment(self, text: str, speaker: str = "Agent") -> bool:
        """Send a transcript segment to the QA system"""
        if not self.current_call_id:
            print("No active call. Start a call first.")
            return False
        
        try:
            response = requests.post(
                f"{self.api_base_url}/api/calls/text",
                json={
                    "call_id": self.current_call_id,
                    "text": text,
                    "speaker": speaker
                },
                timeout=10  # Longer timeout for AI processing
            )
            
            if response.status_code == 200:
                result = response.json()
                qa_result = result.get("qa_analysis", {})
                overall_status = qa_result.get("overall_status", "unknown")
                
                # You can add custom logic here based on QA results
                if overall_status == "fail":
                    print(f"⚠️  QA Alert: Call quality issue detected!")
                    print(f"   Details: {qa_result.get('recommendations', [])}")
                
                return True
            else:
                print(f"Failed to send segment: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"Error sending segment: {e}")
            return False
    
    def end_call(self) -> dict:
        """End the current call and get final summary"""
        if not self.current_call_id:
            print("No active call to end.")
            return {}
        
        try:
            response = requests.post(
                f"{self.api_base_url}/api/calls/end",
                json={"call_id": self.current_call_id},
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                final_summary = result.get("final_summary", {})
                
                print(f"\n{'='*60}")
                print(f"Call {self.current_call_id} ended")
                print(f"{'='*60}")
                print(f"Overall Quality: {final_summary.get('overall_call_quality', 'N/A')}")
                print(f"Script Score: {final_summary.get('final_script_score', 'N/A')}/100")
                print(f"Topic Relevance: {final_summary.get('final_topic_relevance', 'N/A')}/100")
                
                if final_summary.get("key_issues"):
                    print(f"\nKey Issues:")
                    for issue in final_summary["key_issues"]:
                        print(f"  - {issue}")
                
                call_id = self.current_call_id
                self.current_call_id = None
                return result
            else:
                print(f"Failed to end call: {response.status_code} - {response.text}")
                return {}
        except Exception as e:
            print(f"Error ending call: {e}")
            return {}


# Example usage with a simulated call system
def simulate_call_system():
    """Simulate a call system sending real-time transcripts"""
    integration = CallSystemIntegration()
    
    call_id = f"simulated_call_{int(time.time())}"
    
    # Start call
    if not integration.start_call(call_id):
        return
    
    # Simulate receiving transcript segments (in real system, these would come from your call platform)
    segments = [
        ("Hello, thank you for calling. How can I help you?", "Agent"),
        ("Hi, I need help with my account.", "Customer"),
        ("I'd be happy to help. Can you provide your account number?", "Agent"),
        ("Sure, it's 12345.", "Customer"),
        ("Thank you. Let me look that up for you.", "Agent"),
    ]
    
    for text, speaker in segments:
        integration.send_transcript_segment(text, speaker)
        time.sleep(1)  # Simulate real-time delay
    
    # End call
    integration.end_call()


if __name__ == "__main__":
    print("Example Call System Integration")
    print("=" * 60)
    print("\nThis is a template showing how to integrate your call system.")
    print("Adapt this code to work with your specific call platform's API.\n")
    
    simulate_call_system()

