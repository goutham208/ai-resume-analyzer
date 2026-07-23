from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.api.analyze import router as analyze_router
from app.core.config import settings
from app.core.logging import setup_logging


logger = setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

# Register API Routers
app.include_router(analyze_router)

# Static Files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# HTML Templates
templates = Jinja2Templates(directory="app/templates")


@app.on_event("startup")
async def startup_event():
    logger.info("===================================")
    logger.info("AI Resume Analyzer Started")
    logger.info("===================================")


@app.get("/")
async def root():
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "Running Successfully"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }