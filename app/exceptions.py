from fastapi import Request
from fastapi.responses import JSONResponse

async def llm_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=504,
        content={"detail": "External AI service temporarily unavailable"}
    )
