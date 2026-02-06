from fastapi import FastAPI
from app.api.routes import router as api_router
from app.core.config import settings
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(title=settings.APP_NAME)

app.include_router(api_router)

@app.get("/health")
def health_check():
    return {"status": "ok", "env": settings.ENV}
