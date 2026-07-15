from pydantic import BaseModel

from app.config import DESCRIPTION, SERVICE_NAME


class ServiceInfoResponse(BaseModel):
    service: str = SERVICE_NAME
    description: str = DESCRIPTION
    features: list[str] = [
        "GraphQL API (queries + mutations) via Strawberry",
        "Standardised FAAS health/info/version endpoints",
        "Swagger/OpenAPI documentation",
        "Error handling",
        "Structured logging",
    ]
