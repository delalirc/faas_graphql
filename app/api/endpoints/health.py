from typing import Any

from fastapi import APIRouter

from app.mapping.models.openapi import OpenAPISpecifications
from app.mapping.models.responses.health import HealthResponse, VersionResponse
from app.mapping.models.responses.info import ServiceInfoResponse

router = APIRouter(tags=["health"])


@router.get("/info", summary="Get FAAS GraphQL Service Information")
def service_check() -> ServiceInfoResponse:
    """Returns basic information about the FAAS GraphQL Service including service name and version."""
    return ServiceInfoResponse()


@router.get("/version")
def get_application_version() -> VersionResponse:
    """Version check. Version from VERSION env."""
    return VersionResponse()


@router.get("/health")
def get_application_health() -> HealthResponse:
    """Standard health check. Returns status, service, version, database (always null) in body."""
    return HealthResponse()


@router.get("/openapi")
def get_application_openapi() -> dict[str, Any]:
    """OpenAPI specification check."""
    openapi = OpenAPISpecifications()
    return openapi.specifications
