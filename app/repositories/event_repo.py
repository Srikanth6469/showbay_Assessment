from sqlalchemy import select
from app.db.models import SyncedEvent
from app.db.session import async_session

class EventRepo:

    async def get_by_github_id(self, gid):
        async with async_session() as s:
            r = await s.execute(select(SyncedEvent).where(SyncedEvent.github_event_id == gid))
            return r.scalar_one_or_none()

    async def create(self, ev):
        async with async_session() as s:
            s.add(ev)
            await s.commit()
            await s.refresh(ev)
            return ev

    async def get(self, id):
        async with async_session() as s:
            r = await s.execute(select(SyncedEvent).where(SyncedEvent.id == id))
            return r.scalar_one_or_none()

    async def delete(self, ev):
        async with async_session() as s:
            await s.delete(ev)
            await s.commit()
