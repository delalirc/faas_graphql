from fastapi import APIRouter

from app.api.endpoints.v1.graphql import router as graphql_router

router = APIRouter(prefix="/api/v1", tags=["v1"])

router.include_router(graphql_router)
