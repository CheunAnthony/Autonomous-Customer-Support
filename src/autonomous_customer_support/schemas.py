from pydantic import BaseModel, Field
from typing import Optional, List, Dict


class CustomerQuery(BaseModel):
    account_id:str
    message:str
    channel:str = "chat"
    language:str = "en"


class AgentDecision(BaseModel):
    intent:str
    confidence:float
    reason:str


class SupportResponse(BaseModel):
    intent:str
    response:str
    confidence:float
    escalate:bool
    escalation_response:Optional[str] = None
    ticket_required: bool = False
    ticket_id:  Optional[str] = None
    compliance_passed: bool = True
    masked_fields: List[str] = []
    retrieved_sources: List[str] = []
    metadata: Dict = Field(default_factory=dict)


