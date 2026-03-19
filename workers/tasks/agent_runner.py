import time
import json
from celery import shared_task
from api.core.database import SessionLocal
from api.models.agent import AgentRecord, AgentTaskRecord, TaskStatus, AgentStatus

def append_log(db, task: AgentTaskRecord, message: str, level="INFO"):
    log_entry = {"time": time.time(), "level": level, "message": message}
    
    # We need to copy the list because SQLAlchemy json mutation tracking can be tricky
    current_logs = task.logs if task.logs else []
    current_logs.append(log_entry)
    task.logs = current_logs
    
    db.commit()

@shared_task(name="workers.tasks.agent_runner.run_agent_task", bind=True)
def run_agent_task(self, task_id: str, agent_id: str, input_prompt: str):
    db = SessionLocal()
    try:
        task = db.query(AgentTaskRecord).filter(AgentTaskRecord.id == task_id).first()
        agent = db.query(AgentRecord).filter(AgentRecord.id == agent_id).first()
        
        if not task or not agent:
            return
            
        task.status = TaskStatus.PROCESSING
        agent.status = AgentStatus.RUNNING
        db.commit()

        append_log(db, task, f"Starting agent {agent.name}")
        append_log(db, task, f"Tools loaded: {', '.join(agent.tools)}")
        
        # Mocking an Agent execution run for demonstration
        # In a real scenario, you'd integrate LangChain/LlamaIndex here
        time.sleep(2)
        
        if "web_search" in agent.tools:
            append_log(db, task, "Tool usage: Executing 'web_search' for relevant context")
            time.sleep(1.5)
            
        if "summarize_text" in agent.tools:
            append_log(db, task, "Tool usage: Summarizing gathered information")
            time.sleep(1)

        append_log(db, task, f"Storing memory to {agent.memory_type}")
        time.sleep(0.5)

        # Finished processing
        result_data = {
            "output": f"Successfully processed request: '{input_prompt}'. AI reasoning completed.",
            "tool_calls_made": len(agent.tools)
        }
        
        task.result = result_data
        task.status = TaskStatus.COMPLETED
        agent.status = AgentStatus.IDLE
        append_log(db, task, "Task completed successfully")
        
        db.commit()
        return result_data

    except Exception as exc:
        if task:
            task.status = TaskStatus.FAILED
            task.error_message = str(exc)
            append_log(db, task, f"Error during execution: {str(exc)}", level="ERROR")
        if agent:
            agent.status = AgentStatus.ERROR
        db.commit()
        raise self.retry(exc=exc, countdown=2 ** self.request.retries, max_retries=3)
    finally:
        db.close()
