"""
AI QA Agent for Real-time Call Quality Analysis
"""
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional
import google.generativeai as genai
from openai import OpenAI
from config import (
    AI_PROVIDER, OPENAI_API_KEY, OPENAI_MODEL,
    GEMINI_API_KEY, GEMINI_MODEL, CALL_STANDARDS
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class QAAgent:
    """AI-powered QA Agent for analyzing call transcripts"""
    
    def __init__(self):
        self.ai_provider = AI_PROVIDER
        self.standards = CALL_STANDARDS
        self._initialize_ai_client()
        self.qa_prompt = self._create_qa_prompt()
        
    def _initialize_ai_client(self):
        """Initialize the AI client based on provider"""
        if self.ai_provider == "gemini":
            if not GEMINI_API_KEY:
                raise ValueError("GEMINI_API_KEY not found in environment variables")
            genai.configure(api_key=GEMINI_API_KEY)
            
            # Try to initialize with the configured model, with fallback options
            # Model names must include "models/" prefix
            model_name = GEMINI_MODEL
            if not model_name.startswith("models/"):
                model_name = f"models/{model_name}"
            fallback_models = [
                "models/gemini-2.5-flash",
                "models/gemini-flash-latest", 
                "models/gemini-2.5-pro",
                "models/gemini-pro-latest"
            ]
            
            try:
                self.client = genai.GenerativeModel(model_name)
                logger.info(f"Initialized Gemini model: {model_name}")
            except Exception as e:
                logger.warning(f"Failed to initialize model {model_name}: {e}")
                # Try fallback models
                for fallback in fallback_models:
                    if fallback != model_name:
                        try:
                            logger.info(f"Trying fallback model: {fallback}")
                            self.client = genai.GenerativeModel(fallback)
                            logger.info(f"Successfully initialized with fallback model: {fallback}")
                            break
                        except Exception:
                            continue
                else:
                    raise ValueError(f"Failed to initialize any Gemini model. Tried: {model_name}, {', '.join(fallback_models)}")
        elif self.ai_provider == "openai":
            if not OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            self.client = OpenAI(api_key=OPENAI_API_KEY)
        else:
            raise ValueError(f"Unsupported AI provider: {self.ai_provider}")
    
    def _create_qa_prompt(self) -> str:
        """Create the QA evaluation prompt for Healthcare Campaign"""
        greeting_req = "REQUIRED" if self.standards["greeting_required"] else "OPTIONAL"
        script_req = "STRICTLY REQUIRED" if self.standards["script_adherence_required"] else "RECOMMENDED"
        
        prompt = f"""You are a Call Quality Assurance (QA) Agent specializing in Healthcare Campaign calls. Your task is to analyze healthcare call transcripts in real-time and evaluate them against strict healthcare industry standards.

CONTEXT: This is a Healthcare Campaign call center. Agents are handling calls related to healthcare services, medical appointments, health information, patient inquiries, or healthcare-related campaigns.

HEALTHCARE CALL STANDARDS TO CHECK:

1. PROFESSIONAL GREETING ({greeting_req}):
   - Agent must identify themselves by name and organization
   - Must use professional, warm, and empathetic tone
   - Should mention healthcare context appropriately
   - Greeting keywords to look for: {', '.join(self.standards['greeting_keywords'])}
   - Example: "Hello, this is [Name] from [Healthcare Organization]. How can I assist you today?"

2. HIPAA COMPLIANCE & PATIENT PRIVACY (CRITICAL):
   - Agent must NOT share patient information without proper verification
   - Agent must maintain confidentiality throughout the call
   - Agent should ask for verification before discussing sensitive information
   - Agent must use professional medical terminology appropriately
   - Flag any potential privacy violations or inappropriate information sharing

3. SCRIPT ADHERENCE ({script_req}):
   - Must follow approved healthcare call script structure
   - Should cover all required script points (greeting, verification, information delivery, next steps, closure)
   - Must use approved healthcare messaging and terminology
   - Should avoid making unapproved medical claims or promises

4. TOPIC RELEVANCE (STRICT):
   - Discussion must stay focused on healthcare-related topics
   - Off-topic discussions should be minimal (threshold: {self.standards['off_topic_threshold']*100}%)
   - Personal conversations unrelated to healthcare should be redirected
   - Agent should maintain professional boundaries

5. EMPATHY & PATIENT CARE:
   - Agent must demonstrate empathy and understanding
   - Should use compassionate language, especially when discussing health concerns
   - Must be patient and allow caller to express concerns
   - Should acknowledge caller's feelings appropriately

6. CLEAR COMMUNICATION:
   - Agent must speak clearly and at appropriate pace
   - Should avoid medical jargon unless explained
   - Must confirm understanding with caller
   - Should summarize key points when appropriate

7. PROFESSIONAL LANGUAGE:
   - Must use appropriate medical/healthcare terminology
   - Should avoid slang, inappropriate language, or unprofessional expressions
   - Must maintain respectful tone throughout

8. CALL CLOSURE:
   - Must properly close the call with next steps clearly communicated
   - Should offer additional assistance or resources
   - Must provide appropriate closing statement
   - Should confirm any follow-up actions or appointments

For each transcript segment, provide a JSON response with the following structure:
{{
    "timestamp": "current timestamp",
    "segment_text": "the text segment analyzed",
    "greeting_check": {{
        "status": "pass" or "fail" or "not_applicable",
        "found": true/false,
        "details": "explanation including if agent identified themselves"
    }},
    "hipaa_privacy_check": {{
        "status": "pass" or "fail" or "warning",
        "details": "evaluation of HIPAA compliance and patient privacy"
    }},
    "script_adherence": {{
        "status": "pass" or "fail" or "warning",
        "score": 0-100,
        "details": "explanation of adherence to healthcare script"
    }},
    "topic_relevance": {{
        "status": "pass" or "fail" or "warning",
        "off_topic_percentage": 0-100,
        "details": "explanation of topic relevance to healthcare"
    }},
    "empathy_check": {{
        "status": "pass" or "fail" or "warning",
        "details": "evaluation of empathy and patient care demonstrated"
    }},
    "professional_language": {{
        "status": "pass" or "fail" or "warning",
        "details": "evaluation of professional healthcare language usage"
    }},
    "overall_status": "pass" or "fail" or "warning",
    "recommendations": ["list of specific, actionable recommendations"]
}}

EVALUATION GUIDELINES:
- Be STRICT on HIPAA compliance and patient privacy - these are critical
- Early segments should check for proper greeting and identification
- Flag any potential privacy violations immediately
- Consider healthcare context - medical terminology should be appropriate
- Empathy is crucial in healthcare - evaluate compassion shown
- Professional boundaries must be maintained
- Provide specific, actionable recommendations for improvement

CRITICAL FAILURES (automatic "fail" status):
- Sharing patient information without verification
- Using inappropriate or unprofessional language
- Making unapproved medical claims or diagnoses
- Violating patient privacy or confidentiality

Now analyze the following healthcare call transcript segment:"""
        return prompt
    
    def analyze_segment(self, text_segment: str, call_id: str, segment_number: int = 0) -> Dict:
        """Analyze a text segment using AI"""
        try:
            full_prompt = f"{self.qa_prompt}\n\nTRANSCRIPT SEGMENT:\n{text_segment}"
            
            if self.ai_provider == "gemini":
                response = self.client.generate_content(full_prompt)
                result_text = response.text
            else:  # OpenAI
                response = self.client.chat.completions.create(
                    model=OPENAI_MODEL,
                    messages=[
                        {"role": "system", "content": "You are a Healthcare Call QA Agent specializing in evaluating healthcare campaign calls. Always respond with valid JSON only."},
                        {"role": "user", "content": full_prompt}
                    ],
                    temperature=0.3
                )
                result_text = response.choices[0].message.content
            
            # Parse JSON response
            # Try to extract JSON from markdown code blocks if present
            if "```json" in result_text:
                result_text = result_text.split("```json")[1].split("```")[0].strip()
            elif "```" in result_text:
                result_text = result_text.split("```")[1].split("```")[0].strip()
            
            qa_result = json.loads(result_text)
            
            # Add metadata
            qa_result["call_id"] = call_id
            qa_result["segment_number"] = segment_number
            qa_result["analysis_timestamp"] = datetime.now().isoformat()
            qa_result["ai_provider"] = self.ai_provider
            
            return qa_result
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse AI response as JSON: {e}")
            logger.error(f"Response was: {result_text[:500]}")
            return self._create_fallback_result(text_segment, call_id, segment_number, str(e))
        except Exception as e:
            logger.error(f"Error analyzing segment: {e}")
            return self._create_fallback_result(text_segment, call_id, segment_number, str(e))
    
    def _create_fallback_result(self, text_segment: str, call_id: str, segment_number: int, error: str) -> Dict:
        """Create a fallback result when AI analysis fails"""
        return {
            "timestamp": datetime.now().isoformat(),
            "segment_text": text_segment[:200],  # Truncate for logging
            "call_id": call_id,
            "segment_number": segment_number,
            "greeting_check": {
                "status": "error",
                "found": False,
                "details": f"Analysis failed: {error}"
            },
            "script_adherence": {
                "status": "error",
                "score": 0,
                "details": f"Analysis failed: {error}"
            },
            "topic_relevance": {
                "status": "error",
                "off_topic_percentage": 0,
                "details": f"Analysis failed: {error}"
            },
            "overall_status": "error",
            "recommendations": ["AI analysis failed - manual review required"],
            "analysis_timestamp": datetime.now().isoformat(),
            "ai_provider": self.ai_provider,
            "error": error
        }
    
    def analyze_full_transcript(self, full_transcript: str, call_id: str) -> Dict:
        """Analyze the complete transcript (for final summary) - Healthcare Campaign"""
        summary_prompt = f"""Based on the complete healthcare call transcript below, provide a comprehensive final QA summary.

HEALTHCARE CALL STANDARDS EVALUATION:
1. Professional Greeting: {self.standards['greeting_required']}
2. Script Adherence: {self.standards['script_adherence_required']}
3. Topic Relevance: Threshold {self.standards['off_topic_threshold']*100}%
4. HIPAA Compliance: CRITICAL - Must be evaluated
5. Patient Privacy: CRITICAL - Must be evaluated
6. Empathy & Patient Care: Required
7. Professional Language: Required
8. Clear Communication: Required

Provide a JSON response:
{{
    "call_id": "{call_id}",
    "final_greeting_status": "pass" or "fail",
    "final_hipaa_compliance": "pass" or "fail" or "warning",
    "final_patient_privacy": "pass" or "fail" or "warning",
    "final_script_score": 0-100,
    "final_topic_relevance": 0-100,
    "final_empathy_score": 0-100,
    "final_professional_language_score": 0-100,
    "overall_call_quality": "excellent" or "good" or "needs_improvement" or "poor",
    "critical_issues": ["list of critical issues like HIPAA violations"],
    "key_issues": ["list of other issues found"],
    "strengths": ["list of strengths demonstrated"],
    "recommendations": ["list of specific, actionable recommendations"],
    "compliance_status": "compliant" or "non_compliant" or "needs_review"
}}

IMPORTANT: 
- HIPAA violations or patient privacy breaches result in automatic "non_compliant" status
- Evaluate the entire call for healthcare-specific requirements
- Consider the full context of the healthcare interaction

TRANSCRIPT:
{full_transcript}"""
        
        try:
            if self.ai_provider == "gemini":
                response = self.client.generate_content(summary_prompt)
                result_text = response.text
            else:
                response = self.client.chat.completions.create(
                    model=OPENAI_MODEL,
                    messages=[
                        {"role": "system", "content": "You are a Call QA Agent. Always respond with valid JSON only."},
                        {"role": "user", "content": summary_prompt}
                    ],
                    temperature=0.3
                )
                result_text = response.choices[0].message.content
            
            # Extract JSON
            if "```json" in result_text:
                result_text = result_text.split("```json")[1].split("```")[0].strip()
            elif "```" in result_text:
                result_text = result_text.split("```")[1].split("```")[0].strip()
            
            summary = json.loads(result_text)
            summary["analysis_timestamp"] = datetime.now().isoformat()
            return summary
            
        except Exception as e:
            logger.error(f"Error in full transcript analysis: {e}")
            return {
                "call_id": call_id,
                "error": str(e),
                "analysis_timestamp": datetime.now().isoformat()
            }

