from sqlalchemy import Column, String, DateTime, Enum, Float, JSON, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.base import Base
import uuid

class TaskStatus(str, Enum):
    OPEN="open"
    IN_PROGRESS="in_progress"
    BLOCKED="blocked"
    DONE="done"
    ARCHIVED="archived"

class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    assignees = Column(JSON)          # list of emails
    due = Column(DateTime, nullable=True)
    priority = Column(String, nullable=True)
    status = Column(String, default=TaskStatus.OPEN)
    confidence = Column(Float, default=0.0)
    tags = Column(JSON)
    source = Column(JSON)             # {page_id, page_title, url}
    fingerprint = Column(String, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now(), server_default=func.now())
