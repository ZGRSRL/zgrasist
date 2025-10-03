from sqlalchemy.orm import Session
from sqlalchemy import select, update
from datetime import datetime
from app.db.models import Task

def list_tasks(db: Session, status: str | None = None, limit: int = 100):
    stmt = select(Task).order_by(Task.created_at.desc()).limit(limit)
    if status:
        stmt = stmt.where(Task.status == status)
    return db.execute(stmt).scalars().all()

def get_task(db: Session, task_id):
    return db.get(Task, task_id)

def create_task(db: Session, data: dict):
    t = Task(**data)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

def update_task(db: Session, task_id, data: dict):
    t = get_task(db, task_id)
    if not t: 
        return None
    for k, v in data.items(): 
        setattr(t, k, v)
    t.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(t)
    return t

def delete_task(db: Session, task_id):
    t = get_task(db, task_id)
    if not t: 
        return 0
    db.delete(t)
    db.commit()
    return 1
