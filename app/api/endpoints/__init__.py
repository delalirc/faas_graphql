from fastapi import APIRouter

from app.api.endpoints.v1 import router as v1_router
from app.api.endpoints.health import router as health_router

router = APIRouter(prefix="/graphql", tags=["api"])

router.include_router(health_router)
router.include_router(v1_router)
