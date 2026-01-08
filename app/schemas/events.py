from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional
from pydantic import ConfigDict


class GitHubEventIn(BaseModel):
    github_event_id: str
    event_type: str
    repo_name: str
    summary: str

class EventUpdate(BaseModel):
    summary: str = Field(..., min_length=10)

class EventOut(BaseModel):
    id: UUID
    event_type: str
    repo_name: str
    summary: str


    model_config = ConfigDict(from_attributes=True)
