from pydantic import BaseModel, EmailStr
from typing import Optional, Any, Dict, List
from datetime import datetime

class LeadBase(BaseModel):
    company_name: str
    contact_name: Optional[str] = None
    email: EmailStr
    industry: Optional[str] = None
    size: Optional[str] = None
    source: Optional[str] = None

class LeadCreate(LeadBase):
    pass

class LeadResponse(LeadBase):
    id: str
    status: str
    score: int
    created_at: datetime
    updated_at: datetime

class WebhookPayload(BaseModel):
    event: str
    payload: Dict[str, Any]

class GraphState(BaseModel):
    lead_id: str
    current_stage: str
    retries: int = 0
    last_error: Optional[str] = None
    rag_context: Optional[str] = None
    score: int = 0
    service_type: Optional[str] = None
    
    # Internal context
    email_thread_id: Optional[str] = None
    messages: List[Any] = []
