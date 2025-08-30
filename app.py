# app.py

from fastapi import FastAPI, Depends, HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional, List
import pipeline

# --- Configuration ---
# You'd typically load this from a config file or environment variables
API_SECRET_TOKEN = "your_secure_bearer_token_here" 

app = FastAPI()
auth_scheme = HTTPBearer()

# --- Security ---
def verify_token(credentials: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    if credentials.scheme != "Bearer" or credentials.credentials != API_SECRET_TOKEN:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing authentication token",
        )
    return credentials

# --- Pydantic Models for API Schema ---
class SummaryRequest(BaseModel):
    qa_text: str
    
class SummaryResponse(BaseModel):
    summary: str

# --- API Endpoint ---
@app.post("/api/summarize")
async def summarize(
    request: SummaryRequest,
    # token: str = Security(verify_token)
):
    """
    Receives QA text, processes, and returns a summary.
    """
    try:
        summary = await pipeline.process_input(request.qa_text)
        return summary
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}