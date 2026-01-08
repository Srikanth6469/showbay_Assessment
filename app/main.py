
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db.session import init_db
from app.api.routes import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(title="Smart Event Sync Service", lifespan=lifespan)
app.include_router(router)
