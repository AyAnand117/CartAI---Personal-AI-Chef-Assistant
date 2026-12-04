from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.health import router as health_router
from app.db.database import create_database
from app.api.v1.recipes import router as recipes_router
from app.api.v1.ingredients import router as ingredients_router

@asynccontextmanager
async def lifespan(app:FastAPI):
    """
    Applicatoin startup and shutdown lifecycle.
    """
    create_database()
    yield

app = FastAPI(
    title = settings.APP_NAME,
    version = settings.APP_VERSION,
    description = "AI-Powered Recipe-To-Cart Intelligence tool.",
    debug = settings.DEBUG,
    lifespan = lifespan
)

# Registering API routes
app.include_router(health_router, prefix = settings.API_V1_PREFIX)
app.include_router(recipes_router, prefix = settings.API_V1_PREFIX)
app.include_router(ingredients_router, prefix = settings.API_V1_PREFIX)

@app.get("/", tags = ["Root"])
async def root():
    return {
        "message": "Welcome to Cartai",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION
    }