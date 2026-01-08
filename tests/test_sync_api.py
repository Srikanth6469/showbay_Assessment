from httpx import AsyncClient, ASGITransport
import pytest
from app.main import app

@pytest.mark.asyncio
async def test_full_flow(monkeypatch):

    import uuid

    async def fake_fetch(username):
        return [{
            "id": str(uuid.uuid4()),
            "type": "PushEvent",
            "repo": {"name": "demo/repo"},
            "created_at": "2024-01-01T00:00:00Z"
    }]

    import app.api.routes as routes
    monkeypatch.setattr(routes, "fetch_events", fake_fetch)


    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.post("/sync/test")
        assert r.status_code == 200

        eid = r.json()[0]["id"]
        g = await ac.get(f"/events/{eid}")
        assert g.status_code == 200

        u = await ac.put(f"/events/{eid}", json={"summary": "Milestone commit"})
        assert u.status_code == 200

        d = await ac.delete(f"/events/{eid}")
        assert d.status_code == 204
