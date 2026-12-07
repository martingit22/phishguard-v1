"""
PhishGuard – FastAPI application entrypoint.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.config import get_settings

logger = logging.getLogger("phishguard")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup / shutdown events."""
    settings = get_settings()
    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )
    logger.info("%s starting up (debug=%s)", settings.app_name, settings.debug)
    yield
    logger.info("%s shutting down", settings.app_name)


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        description="Professional phishing email analyzer for SOC Analyst workflows",
        version="0.1.0",
        lifespan=lifespan,
        docs_url="/api/docs" if settings.debug else None,
        redoc_url="/api/redoc" if settings.debug else None,
    )

    # Mount static files (frontend)
    try:
        app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
    except RuntimeError:
        # Directory may not exist yet during early development
        pass

    @app.get("/", include_in_schema=False)
    async def root():
        """Serve the frontend."""
        return FileResponse("frontend/index.html")

    @app.get("/health")
    async def health():
        """Simple health check for monitoring."""
        return {
            "status": "ok",
            "service": settings.app_name,
            "version": "0.1.0",
        }

    # API routes will be included in later steps
    # from app.api.routes import router
    # app.include_router(router, prefix="/api/v1")

    return app


app = create_app()
