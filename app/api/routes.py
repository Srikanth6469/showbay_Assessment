from fastapi import APIRouter, HTTPException
from app.services.app_services import fetch_events
from app.repositories.event_repo import EventRepo
from app.db.models import SyncedEvent
from app.schemas.events import EventOut, EventUpdate
from uuid import UUID

router = APIRouter()

repo = EventRepo()

@router.post("/sync/{username}", response_model=list[EventOut])
async def sync_user(username: str):
    data = await fetch_events(username)
    saved = []

    for e in data:
        if not await repo.get_by_github_id(e["id"]):
            ev = SyncedEvent(
                github_event_id=e["id"],
                event_type=e["type"],
                repo_name=e["repo"]["name"],
                summary=f'{e["type"]} on {e["repo"]["name"]}',
                raw_payload=e
            )
            saved.append(await repo.create(ev))
    return saved

@router.get("/events/{id}", response_model=EventOut)
async def get_event(id: UUID):
    ev = await repo.get(id)
    if not ev:
        raise HTTPException(404)
    return ev

@router.put("/events/{id}", response_model=EventOut)
async def update_event(id: UUID, data: EventUpdate):
    ev = await repo.get(id)
    if not ev:
        raise HTTPException(404)
    ev.summary = data.summary
    return await repo.create(ev)

@router.delete("/events/{id}", status_code=204)
async def delete_event(id: UUID):
    ev = await repo.get(id)
    if not ev:
        raise HTTPException(404)
    await repo.delete(ev)
