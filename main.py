"""
Main FastAPI Application for Real-time Call QA System
"""
from fastapi import FastAPI, HTTPException, status, Path
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import uvicorn
from call_monitor import CallMonitor
from config import API_HOST, API_PORT

app = FastAPI(
    title="Call QA System API",
    description="""
    Real-time Call Quality Assurance System using AI (Gemini/GPT).
    
    This API allows you to:
    * Start and monitor live calls
    * Send real-time transcript segments
    * Get AI-powered QA analysis
    * Track call quality metrics
    
    ## Features
    - Real-time transcript processing
    - AI-powered quality analysis
    - Greeting verification
    - Script adherence monitoring
    - Topic relevance tracking
    - Automatic file logging
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    tags_metadata=[
        {
            "name": "Calls",
            "description": "Operations for managing and monitoring calls",
        },
        {
            "name": "Health",
            "description": "Health check endpoints",
        },
    ],
)

# Initialize call monitor
call_monitor = CallMonitor()


# Request/Response Models
class StartCallRequest(BaseModel):
    call_id: str = Field(
        ...,
        description="Unique identifier for the call",
        example="call_12345"
    )
    
    class Config:
        schema_extra = {
            "example": {
                "call_id": "call_12345"
            }
        }


class StartCallResponse(BaseModel):
    status: str = Field(..., description="Status of the operation", example="success")
    call_id: str = Field(..., description="Call identifier", example="call_12345")
    transcript_file: str = Field(..., description="Path to transcript file")
    start_time: str = Field(..., description="Call start timestamp")


class TextSegmentRequest(BaseModel):
    call_id: str = Field(
        ...,
        description="Unique identifier for the call",
        example="call_12345"
    )
    text: str = Field(
        ...,
        description="Transcript text segment from the call",
        example="Hello, thank you for calling ABC Company. How can I assist you today?"
    )
    speaker: Optional[str] = Field(
        default="Agent",
        description="Speaker identifier (Agent or Customer)",
        example="Agent"
    )
    
    class Config:
        schema_extra = {
            "example": {
                "call_id": "call_12345",
                "text": "Hello, thank you for calling ABC Company. How can I assist you today?",
                "speaker": "Agent"
            }
        }


class QAAnalysis(BaseModel):
    """QA Analysis result structure"""
    timestamp: str
    segment_text: str
    call_id: str
    segment_number: int
    greeting_check: Dict[str, Any]
    script_adherence: Dict[str, Any]
    topic_relevance: Dict[str, Any]
    overall_status: str
    recommendations: List[str]


class TextSegmentResponse(BaseModel):
    status: str = Field(..., description="Status of the operation", example="success")
    call_id: str = Field(..., description="Call identifier", example="call_12345")
    segment_number: int = Field(..., description="Segment sequence number", example=1)
    transcript_written: bool = Field(..., description="Whether transcript was written", example=True)
    qa_analysis: Dict[str, Any] = Field(..., description="QA analysis result")


class EndCallRequest(BaseModel):
    call_id: str = Field(
        ...,
        description="Unique identifier for the call",
        example="call_12345"
    )
    
    class Config:
        schema_extra = {
            "example": {
                "call_id": "call_12345"
            }
        }


class EndCallResponse(BaseModel):
    status: str = Field(..., description="Status of the operation", example="success")
    call_id: str = Field(..., description="Call identifier", example="call_12345")
    transcript_file: str = Field(..., description="Path to transcript file")
    final_summary: Optional[Dict[str, Any]] = Field(None, description="Final QA summary")
    call_duration: Optional[str] = Field(None, description="Call duration")
    total_segments: int = Field(..., description="Total number of segments processed", example=10)


class CallStatusResponse(BaseModel):
    start_time: str = Field(..., description="Call start timestamp")
    transcript_file: str = Field(..., description="Path to transcript file")
    segment_count: int = Field(..., description="Number of segments processed")
    last_analysis_time: Optional[str] = Field(None, description="Last QA analysis timestamp")


class ActiveCallsResponse(BaseModel):
    active_calls: List[str] = Field(..., description="List of active call IDs")
    count: int = Field(..., description="Number of active calls", example=2)


# API Endpoints
@app.get(
    "/",
    tags=["Health"],
    summary="API Information",
    description="Get API information and available endpoints"
)
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Call QA System API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "endpoints": {
            "start_call": "POST /api/calls/start",
            "send_text": "POST /api/calls/text",
            "end_call": "POST /api/calls/end",
            "call_status": "GET /api/calls/{call_id}/status",
            "active_calls": "GET /api/calls/active"
        }
    }


@app.post(
    "/api/calls/start",
    response_model=StartCallResponse,
    tags=["Calls"],
    status_code=status.HTTP_200_OK,
    summary="Start a new call",
    description="""
    Start monitoring a new call session.
    
    This endpoint:
    * Creates a new call session with the provided call_id
    * Initializes a transcript file for logging
    * Prepares the QA agent for real-time analysis
    
    **Note**: Call IDs must be unique. If a call with the same ID already exists, an error will be returned.
    """,
    responses={
        200: {
            "description": "Call started successfully",
            "content": {
                "application/json": {
                    "example": {
                        "status": "success",
                        "call_id": "call_12345",
                        "transcript_file": "transcripts/call_call_12345_20240101_120000.txt",
                        "start_time": "2024-01-01T12:00:00"
                    }
                }
            }
        },
        400: {"description": "Bad request - Call ID already exists or invalid"},
        500: {"description": "Internal server error"}
    }
)
async def start_call(request: StartCallRequest):
    """Start monitoring a new call"""
    try:
        result = call_monitor.start_call(request.call_id)
        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["message"])
        return JSONResponse(content=result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/api/calls/text",
    response_model=TextSegmentResponse,
    tags=["Calls"],
    status_code=status.HTTP_200_OK,
    summary="Send transcript segment",
    description="""
    Send a text segment from a live call for real-time processing.
    
    This endpoint:
    * Writes the transcript segment to the call's transcript file
    * Analyzes the segment using AI for QA compliance
    * Returns immediate QA feedback
    
    **Usage**: Call this endpoint repeatedly as new transcript segments arrive from your call system.
    Each segment is analyzed for:
    - Greeting compliance
    - Script adherence
    - Topic relevance
    
    The QA analysis result is included in the response and also logged to a JSON file.
    """,
    responses={
        200: {
            "description": "Text segment processed successfully",
            "content": {
                "application/json": {
                    "example": {
                        "status": "success",
                        "call_id": "call_12345",
                        "segment_number": 1,
                        "transcript_written": True,
                        "qa_analysis": {
                            "overall_status": "pass",
                            "greeting_check": {"status": "pass", "found": True},
                            "script_adherence": {"status": "pass", "score": 95},
                            "topic_relevance": {"status": "pass", "off_topic_percentage": 5}
                        }
                    }
                }
            }
        },
        400: {"description": "Bad request - Call not found or invalid data"},
        500: {"description": "Internal server error"}
    }
)
async def receive_text_segment(request: TextSegmentRequest):
    """Receive and process a text segment from a live call"""
    try:
        result = await call_monitor.process_text_segment(
            call_id=request.call_id,
            text=request.text,
            speaker=request.speaker
        )
        
        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["message"])
        
        return JSONResponse(content=result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/api/calls/end",
    response_model=EndCallResponse,
    tags=["Calls"],
    status_code=status.HTTP_200_OK,
    summary="End a call",
    description="""
    End call monitoring and generate final QA summary.
    
    This endpoint:
    * Finalizes the transcript file
    * Performs a comprehensive analysis of the entire call
    * Generates a final QA summary with overall quality metrics
    * Returns call statistics and recommendations
    
    The final summary includes:
    - Overall call quality rating
    - Final script adherence score
    - Topic relevance score
    - Key issues and strengths
    - Actionable recommendations
    """,
    responses={
        200: {
            "description": "Call ended successfully",
            "content": {
                "application/json": {
                    "example": {
                        "status": "success",
                        "call_id": "call_12345",
                        "transcript_file": "transcripts/call_call_12345_20240101_120000.txt",
                        "total_segments": 15,
                        "final_summary": {
                            "overall_call_quality": "good",
                            "final_script_score": 88,
                            "final_topic_relevance": 92
                        }
                    }
                }
            }
        },
        400: {"description": "Bad request - Call not found"},
        500: {"description": "Internal server error"}
    }
)
async def end_call(request: EndCallRequest):
    """End call monitoring and get final summary"""
    try:
        result = await call_monitor.end_call(request.call_id)
        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["message"])
        return JSONResponse(content=result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/api/calls/{call_id}/status",
    response_model=CallStatusResponse,
    tags=["Calls"],
    summary="Get call status",
    description="""
    Get the current status and statistics of an active call.
    
    Returns:
    - Call start time
    - Transcript file path
    - Number of segments processed
    - Last analysis timestamp
    """,
    responses={
        200: {
            "description": "Call status retrieved successfully",
            "content": {
                "application/json": {
                    "example": {
                        "start_time": "2024-01-01T12:00:00",
                        "transcript_file": "transcripts/call_call_12345_20240101_120000.txt",
                        "segment_count": 10,
                        "last_analysis_time": "2024-01-01T12:05:00"
                    }
                }
            }
        },
        404: {"description": "Call not found"}
    }
)
async def get_call_status(
    call_id: str = Path(..., description="Call identifier", example="call_12345")
):
    """Get the current status of a call"""
    call_status = call_monitor.get_call_status(call_id)
    if call_status is None:
        raise HTTPException(status_code=404, detail=f"Call {call_id} not found")
    return JSONResponse(content=call_status)


@app.get(
    "/api/calls/active",
    response_model=ActiveCallsResponse,
    tags=["Calls"],
    summary="List active calls",
    description="""
    Get a list of all currently active calls.
    
    Returns the call IDs of all calls that have been started but not yet ended.
    """,
    responses={
        200: {
            "description": "Active calls retrieved successfully",
            "content": {
                "application/json": {
                    "example": {
                        "active_calls": ["call_12345", "call_67890"],
                        "count": 2
                    }
                }
            }
        }
    }
)
async def list_active_calls():
    """List all currently active calls"""
    active_calls = call_monitor.list_active_calls()
    return JSONResponse(content={"active_calls": active_calls, "count": len(active_calls)})


@app.get(
    "/health",
    tags=["Health"],
    summary="Health check",
    description="Check if the API is running and healthy",
    responses={
        200: {
            "description": "Service is healthy",
            "content": {
                "application/json": {
                    "example": {"status": "healthy"}
                }
            }
        }
    }
)
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=API_HOST,
        port=API_PORT,
        reload=True,
        log_level="info"
    )

