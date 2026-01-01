"""
Test client script to demonstrate the Call QA System
"""
import requests
import time
import json

BASE_URL = "http://localhost:8000"

def test_call_qa_system():
    """Test the call QA system with sample call data"""
    
    call_id = f"test_call_{int(time.time())}"
    
    print(f"\n{'='*60}")
    print(f"Testing Call QA System - Call ID: {call_id}")
    print(f"{'='*60}\n")
    
    # 1. Start a call
    print("1. Starting call...")
    response = requests.post(
        f"{BASE_URL}/api/calls/start",
        json={"call_id": call_id}
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # 2. Send text segments
    test_segments = [
        {
            "text": "Hello, thank you for calling ABC Company. My name is Sarah. How can I assist you today?",
            "speaker": "Agent"
        },
        {
            "text": "Hi, I'm interested in learning about your services.",
            "speaker": "Customer"
        },
        {
            "text": "Great! I'd be happy to help you with that. We offer a variety of services including consulting, implementation, and support. Which area are you most interested in?",
            "speaker": "Agent"
        },
        {
            "text": "I'm looking for consulting services for my business.",
            "speaker": "Customer"
        },
        {
            "text": "Perfect! Our consulting services include business analysis, strategy development, and process optimization. Would you like me to schedule a consultation call?",
            "speaker": "Agent"
        },
        {
            "text": "Yes, that would be great. When are you available?",
            "speaker": "Customer"
        },
        {
            "text": "I can schedule you for next Tuesday at 2 PM. Does that work for you?",
            "speaker": "Agent"
        },
        {
            "text": "That works perfectly. Thank you!",
            "speaker": "Customer"
        },
        {
            "text": "You're welcome! I'll send you a confirmation email with all the details. Is there anything else I can help you with today?",
            "speaker": "Agent"
        },
        {
            "text": "No, that's all. Thank you again!",
            "speaker": "Customer"
        },
        {
            "text": "Thank you for calling ABC Company. Have a great day!",
            "speaker": "Agent"
        }
    ]
    
    print("2. Sending text segments...")
    for i, segment in enumerate(test_segments, 1):
        print(f"\n   Segment {i}:")
        print(f"   {segment['speaker']}: {segment['text'][:60]}...")
        
        response = requests.post(
            f"{BASE_URL}/api/calls/text",
            json={
                "call_id": call_id,
                "text": segment["text"],
                "speaker": segment["speaker"]
            }
        )
        
        if response.status_code == 200:
            result = response.json()
            qa = result.get("qa_analysis", {})
            overall = qa.get("overall_status", "unknown")
            print(f"   QA Status: {overall}")
            
            if "greeting_check" in qa:
                greeting_status = qa["greeting_check"].get("status", "unknown")
                print(f"   Greeting Check: {greeting_status}")
        else:
            print(f"   Error: {response.status_code} - {response.text}")
        
        time.sleep(0.5)  # Small delay between segments
    
    # 3. Check call status
    print(f"\n3. Checking call status...")
    response = requests.get(f"{BASE_URL}/api/calls/{call_id}/status")
    if response.status_code == 200:
        status = response.json()
        print(f"   Segments processed: {status.get('segment_count', 0)}")
        print(f"   Last analysis: {status.get('last_analysis_time', 'N/A')}")
    
    # 4. End the call
    print(f"\n4. Ending call...")
    response = requests.post(
        f"{BASE_URL}/api/calls/end",
        json={"call_id": call_id}
    )
    print(f"   Status: {response.status_code}")
    result = response.json()
    print(f"   Transcript file: {result.get('transcript_file', 'N/A')}")
    
    if "final_summary" in result:
        summary = result["final_summary"]
        print(f"\n   Final QA Summary:")
        print(f"   - Overall Quality: {summary.get('overall_call_quality', 'N/A')}")
        print(f"   - Script Score: {summary.get('final_script_score', 'N/A')}")
        print(f"   - Topic Relevance: {summary.get('final_topic_relevance', 'N/A')}")
    
    print(f"\n{'='*60}")
    print("Test completed! Check the 'transcripts' and 'qa_logs' directories for output files.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    try:
        # Check if server is running
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            test_call_qa_system()
        else:
            print(f"Server health check failed. Make sure the server is running at {BASE_URL}")
    except requests.exceptions.ConnectionError:
        print(f"Could not connect to server at {BASE_URL}")
        print("Please make sure the server is running:")
        print("  python main.py")
    except Exception as e:
        print(f"Error: {e}")

