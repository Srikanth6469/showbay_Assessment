from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime
from sqlalchemy import Column, JSON
from typing import Optional, List

class SyncedEvent(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    github_event_id: str = Field(index=True, unique=True)
    event_type: str
    repo_name: str
    summary: str
    raw_payload: Optional[dict] = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)
