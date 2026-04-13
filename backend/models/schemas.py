from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    query: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    reply: str
    sources: List[str] = []

class EvaluationRequest(BaseModel):
    enterprise_id: str
    year: int

class ReportRequest(BaseModel):
    enterprise_id: str
    report_type: str
