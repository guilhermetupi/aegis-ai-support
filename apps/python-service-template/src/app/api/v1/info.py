from app.core.config import settings
from app.core.logger import logger

from fastapi import APIRouter, Request

info_router = APIRouter(tags=["info"])


@info_router.get("/version", tags=["version"])
def version():
    return {
        "version": "1.0.0",
        "environment": settings.environment,
    }


@info_router.get("/debug/config", tags=["debug"])
def debug_config(request: Request) -> dict[str, str | int]:
    logger.warning(
        "debug_config_accessed",
        ip=request.client.host if request.client else "unknown",
        request_id=request.state.request_id,
    )

    return {
        "database_url": (
            "**configured**" if settings.database_url else "**not configured**"
        ),
        "log_level": settings.log_level,
        "max_connections": settings.max_connections,
        "environment": settings.environment,
    }
