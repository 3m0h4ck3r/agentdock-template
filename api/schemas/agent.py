from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
from api.models.agent import AgentStatus, TaskStatus

class AgentCreate(BaseModel):
    name: str
    description: Optional[str] = None
    tools: List[str] = []
    memory_type: str = "vector_db"

class AgentResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
    tools: List[str]
    memory_type: str
    status: AgentStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AgentTaskCreate(BaseModel):
    agent_id: str
    input_prompt: str

class AgentTaskResponse(BaseModel):
    id: str
    agent_id: str
    status: TaskStatus
    input_prompt: str
    result: Optional[Dict[str, Any]] = None
    logs: List[Dict[str, Any]] = []
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
