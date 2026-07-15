from pydantic import BaseModel, Field

from app.config import SERVICE_NAME, get_version_string
from app.mapping.models.status import ServiceStatus


class HealthResponse(BaseModel):
    status: ServiceStatus = ServiceStatus.ACTIVE
    service: str = SERVICE_NAME
    version: str = Field(default_factory=get_version_string)
    database: str | None = None
    """Always ``None`` — this service has no database, unlike faas_template."""


class VersionResponse(BaseModel):
    """Version response: same service/version source as HealthResponse (VERSION env)."""

    service: str = SERVICE_NAME
    version: str = Field(default_factory=get_version_string)
