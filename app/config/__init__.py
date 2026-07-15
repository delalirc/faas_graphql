import os


SERVICE_NAME = "FAAS GraphQL Example"


def get_version_string() -> str:
    return os.getenv("VERSION") or "Version Unknown"


VERSION = get_version_string()
DESCRIPTION = "FAAS GraphQL Example — FastAPI + Strawberry GraphQL demo service"
