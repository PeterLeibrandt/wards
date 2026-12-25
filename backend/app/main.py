from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from app.api.router import router

app = FastAPI(title="Ward Operations Dashboard API", version="0.1.0")
app.include_router(router)

# Hosted builds serve React and the API from one origin. Locally, use the Vite server.
FRONTEND_DIST = Path(__file__).resolve().parents[2] / "frontend" / "dist"
if FRONTEND_DIST.is_dir():
    app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, error: RequestValidationError):
    # FastAPI's default validation output can echo passwords or entire request bodies.
    return JSONResponse(status_code=422, content={"detail": [
        {"loc": item["loc"], "type": item["type"]} for item in error.errors()
    ]})
