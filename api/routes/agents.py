from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from api.core.database import get_db
from api.schemas.agent import AgentCreate, AgentResponse, AgentTaskCreate, AgentTaskResponse
from api.models.agent import AgentRecord, AgentTaskRecord, AgentStatus, TaskStatus
from workers.celery_app import celery_app
from typing import List

router = APIRouter()

@router.post("/agents", response_model=AgentResponse)
def create_agent(agent_in: AgentCreate, db: Session = Depends(get_db)):
    """Creates a new AI Agent definition."""
    db_agent = AgentRecord(
        name=agent_in.name,
        description=agent_in.description,
        tools=agent_in.tools,
        memory_type=agent_in.memory_type,
        status=AgentStatus.IDLE
    )
    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)
    return db_agent

@router.get("/agents", response_model=List[AgentResponse])
def list_agents(db: Session = Depends(get_db)):
    """List all configured agents."""
    return db.query(AgentRecord).all()

@router.post("/tasks", response_model=AgentTaskResponse)
def create_agent_task(task_in: AgentTaskCreate, db: Session = Depends(get_db)):
    """Dispatches a task to a specific agent."""
    agent = db.query(AgentRecord).filter(AgentRecord.id == task_in.agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
        
    db_task = AgentTaskRecord(
        agent_id=task_in.agent_id,
        input_prompt=task_in.input_prompt,
        status=TaskStatus.PENDING
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    # Dispatch to Celery
    celery_app.send_task(
        "workers.tasks.agent_runner.run_agent_task",
        args=[db_task.id, task_in.agent_id, task_in.input_prompt]
    )
    
    return db_task

@router.get("/tasks/{task_id}", response_model=AgentTaskResponse)
def get_task(task_id: str, db: Session = Depends(get_db)):
    """Fetches the status and results of a specific agent task."""
    task = db.query(AgentTaskRecord).filter(AgentTaskRecord.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task
