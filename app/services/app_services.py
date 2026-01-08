import httpx

GITHUB_URL = "https://api.github.com/users/{user}/events/public"

async def fetch_events(username: str):
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(GITHUB_URL.format(user=username))
    r.raise_for_status()
    return r.json()
