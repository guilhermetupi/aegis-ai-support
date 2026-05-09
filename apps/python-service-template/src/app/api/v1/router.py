from app.api.v1.health import health_router
from app.api.v1.info import info_router

from fastapi import APIRouter

router_v1 = APIRouter(prefix="/api/v1")


router_v1.include_router(health_router)
router_v1.include_router(info_router)
