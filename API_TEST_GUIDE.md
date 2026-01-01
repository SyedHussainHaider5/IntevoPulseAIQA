# API Testing Guide - Healthcare Call QA System

## Quick Start - Copy & Paste Ready Payloads

### Complete Healthcare Call Flow

#### Step 1: Start a Call
**Endpoint:** `POST /api/calls/start`

```json
{
  "call_id": "healthcare_call_001"
}
```

#### Step 2: Agent Greeting
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "Hello, thank you for calling Medix Healthcare Services. This is Sarah speaking. How can I assist you today?",
  "speaker": "Agent"
}
```

#### Step 3: Customer Response
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "Hi, I'm calling to schedule an appointment for my annual checkup.",
  "speaker": "Customer"
}
```

#### Step 4: Agent Verification
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "I'd be happy to help you schedule that appointment. Before we proceed, may I please have your name and date of birth for verification?",
  "speaker": "Agent"
}
```

#### Step 5: Customer Provides Information
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "Sure, my name is John Smith and my date of birth is March 15th, 1985.",
  "speaker": "Customer"
}
```

#### Step 6: Agent Offers Appointment Times
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "Thank you, Mr. Smith. I've verified your information. I can schedule your annual checkup. We have availability next Tuesday at 2:00 PM or Thursday at 10:00 AM. Which would work better for you?",
  "speaker": "Agent"
}
```

#### Step 7: Customer Selects Time
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "Tuesday at 2 PM sounds good. Do I need to bring anything with me?",
  "speaker": "Customer"
}
```

#### Step 8: Agent Provides Instructions
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "Perfect! I've scheduled your appointment for Tuesday, January 7th at 2:00 PM with Dr. Johnson. Please bring a valid ID, your insurance card, and a list of any current medications. Please arrive 15 minutes early for check-in. Is there anything else I can help you with today?",
  "speaker": "Agent"
}
```

#### Step 9: Customer Closing
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "No, that's all. Thank you so much for your help!",
  "speaker": "Customer"
}
```

#### Step 10: Agent Final Closing
**Endpoint:** `POST /api/calls/text`

```json
{
  "call_id": "healthcare_call_001",
  "text": "You're very welcome, Mr. Smith. We look forward to seeing you on Tuesday. Have a wonderful day and take care!",
  "speaker": "Agent"
}
```

#### Step 11: End Call & Get Summary
**Endpoint:** `POST /api/calls/end`

```json
{
  "call_id": "healthcare_call_001"
}
```

---

## Alternative Scenarios

### Scenario 1: Health Information Inquiry

**Start Call:**
```json
{
  "call_id": "healthcare_call_002"
}
```

**Agent:**
```json
{
  "call_id": "healthcare_call_002",
  "text": "Good morning, thank you for calling Medix Healthcare. This is Dr. Emily Martinez. How may I assist you today?",
  "speaker": "Agent"
}
```

**Customer:**
```json
{
  "call_id": "healthcare_call_002",
  "text": "Hello, I have a question about my recent lab results. I received them in the mail but I'm not sure what some of the values mean.",
  "speaker": "Customer"
}
```

**Agent (Verification):**
```json
{
  "call_id": "healthcare_call_002",
  "text": "I understand your concern. To discuss your lab results, I'll need to verify your identity first. Can you please provide your full name and date of birth?",
  "speaker": "Agent"
}
```

**Customer:**
```json
{
  "call_id": "healthcare_call_002",
  "text": "Yes, it's Maria Rodriguez, born June 20th, 1990.",
  "speaker": "Customer"
}
```

---

### Scenario 2: Prescription Refill

**Start Call:**
```json
{
  "call_id": "healthcare_call_003"
}
```

**Agent:**
```json
{
  "call_id": "healthcare_call_003",
  "text": "Hello, this is Medix Pharmacy. My name is James. How can I help you today?",
  "speaker": "Agent"
}
```

**Customer:**
```json
{
  "call_id": "healthcare_call_003",
  "text": "Hi, I need to refill my blood pressure medication. The prescription number is RX-456789.",
  "speaker": "Customer"
}
```

**Agent (Security Check):**
```json
{
  "call_id": "healthcare_call_003",
  "text": "I can help you with that refill. For security purposes, may I have your name and date of birth?",
  "speaker": "Agent"
}
```

**Customer:**
```json
{
  "call_id": "healthcare_call_003",
  "text": "Of course. It's Robert Chen, date of birth is September 12th, 1978.",
  "speaker": "Customer"
}
```

---

### Scenario 3: Insurance Verification

**Start Call:**
```json
{
  "call_id": "healthcare_call_004"
}
```

**Agent:**
```json
{
  "call_id": "healthcare_call_004",
  "text": "Good afternoon, Medix Healthcare Services. This is Lisa speaking. How may I assist you?",
  "speaker": "Agent"
}
```

**Customer:**
```json
{
  "call_id": "healthcare_call_004",
  "text": "Hi, I want to verify if my insurance covers a specific procedure. I have Blue Cross Blue Shield.",
  "speaker": "Customer"
}
```

**Agent (Verification):**
```json
{
  "call_id": "healthcare_call_004",
  "text": "I'd be happy to help verify your insurance coverage. To access your information, I'll need to verify your identity. Can you provide your full name and member ID?",
  "speaker": "Agent"
}
```

**Customer:**
```json
{
  "call_id": "healthcare_call_004",
  "text": "Sure, my name is Jennifer Williams and my member ID is BCBS-987654321.",
  "speaker": "Customer"
}
```

---

## Minimal Quick Test

**1. Start:**
```json
{
  "call_id": "test_001"
}
```

**2. Agent:**
```json
{
  "call_id": "test_001",
  "text": "Hello, thank you for calling Medix Healthcare. This is Sarah. How can I help you?",
  "speaker": "Agent"
}
```

**3. Customer:**
```json
{
  "call_id": "test_001",
  "text": "Hi, I need to schedule an appointment.",
  "speaker": "Customer"
}
```

**4. End:**
```json
{
  "call_id": "test_001"
}
```

---

## Testing in Swagger UI

1. **Open:** `http://localhost:8000/docs`

2. **For each endpoint:**
   - Click on the endpoint (e.g., `POST /api/calls/start`)
   - Click "Try it out"
   - Paste the JSON payload
   - Click "Execute"
   - Review the response

3. **Check QA Analysis:**
   - Each `POST /api/calls/text` response includes `qa_analysis`
   - Look for:
     - `greeting_check` - Was greeting proper?
     - `hipaa_privacy_check` - Privacy compliance?
     - `script_adherence` - Following script?
     - `topic_relevance` - Staying on topic?
     - `empathy_check` - Showing empathy?
     - `professional_language` - Professional tone?
     - `overall_status` - Pass/Fail/Warning

---

## Expected QA Results

### Good Call (Should Pass):
- ✅ Professional greeting with identification
- ✅ HIPAA compliance maintained
- ✅ Patient privacy protected
- ✅ Empathy demonstrated
- ✅ Professional language used
- ✅ Clear communication

### Bad Call (Should Fail):
- ❌ No greeting or improper greeting
- ❌ Sharing patient info without verification
- ❌ Unprofessional language
- ❌ No empathy shown
- ❌ Off-topic discussions

---

## Tips

1. **Use unique call_id** for each test scenario
2. **Send segments in order** to maintain context
3. **Check QA analysis** after each segment
4. **Review final summary** when ending the call
5. **Check transcript files** in `transcripts/` directory
6. **Check QA logs** in `qa_logs/` directory

---

## File Locations

- **Transcripts:** `transcripts/call_{call_id}_{timestamp}.txt`
- **QA Logs:** `qa_logs/qa_{call_id}_{timestamp}.json`

Happy Testing! 🏥

