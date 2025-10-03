from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from app.db.session import SessionLocal
from app.db.repo_tasks import list_tasks, get_task, create_task, update_task, delete_task

router = APIRouter(prefix="/tasks", tags=["tasks"])

class TaskIn(BaseModel):
    title: str
    assignees: Optional[List[str]] = None
    due: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = "open"
    confidence: Optional[float] = 0.0
    tags: Optional[List[str]] = None
    source: Optional[dict] = None
    fingerprint: Optional[str] = None

class TaskOut(TaskIn):
    id: str = Field(..., description="UUID")

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally: 
        db.close()

@router.get("", response_model=List[TaskOut])
def api_list(status: Optional[str] = None, limit: int = 100, db=Depends(get_db)):
    return list_tasks(db, status=status, limit=limit)

@router.get("/{task_id}", response_model=TaskOut)
def api_get(task_id: str, db=Depends(get_db)):
    t = get_task(db, task_id)
    if not t: 
        raise HTTPException(404, "Task not found")
    return t

@router.post("", response_model=TaskOut)
def api_create(payload: TaskIn, db=Depends(get_db)):
    return create_task(db, payload.model_dump(exclude_unset=True))

@router.patch("/{task_id}", response_model=TaskOut)
def api_update(task_id: str, payload: TaskIn, db=Depends(get_db)):
    t = update_task(db, task_id, payload.model_dump(exclude_unset=True))
    if not t: 
        raise HTTPException(404, "Task not found")
    return t

@router.delete("/{task_id}")
def api_delete(task_id: str, db=Depends(get_db)):
    n = delete_task(db, task_id)
    if not n: 
        raise HTTPException(404, "Task not found")
    return {"deleted": True}

@router.get("/stats/summary")
def task_stats(db=Depends(get_db)):
    """Görev istatistikleri"""
    from app.db.models import Task
    total = db.query(Task).count()
    open_tasks = db.query(Task).filter(Task.status == "open").count()
    in_progress = db.query(Task).filter(Task.status == "in_progress").count()
    done = db.query(Task).filter(Task.status == "done").count()
    
    return {
        "total": total,
        "open": open_tasks,
        "in_progress": in_progress,
        "done": done
    }
