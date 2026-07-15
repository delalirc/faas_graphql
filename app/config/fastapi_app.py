from fastapi import FastAPI

from app.api.endpoints import router as api_router
from app.config import DESCRIPTION, SERVICE_NAME, VERSION
from app.utils import logger
from app.utils.middleware.exceptions import register_exception_handlers
from app.utils.middleware.loggers import LoggingMiddleware
from app.utils.misc.swagger import override_openapi_schema, read_swagger_specification


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    logger.info("Starting the application")

    try:
        specification = read_swagger_specification("./app/api/swagger/swagger.yaml")
        logger.info("Loaded OpenAPI specification")
    except OSError as exc:
        logger.warning(f"OpenAPI specification not loaded ({exc!s}); using defaults")
        specification = {
            "info": {
                "title": SERVICE_NAME,
                "description": DESCRIPTION,
                "version": VERSION,
            }
        }

    app = FastAPI(
        title=specification["info"]["title"],
        description=specification["info"]["description"],
        version=specification["info"]["version"],
        debug=False,
    )

    if specification:
        override_openapi_schema(app, specification)

    logger.info("Registering middleware")
    app.add_middleware(LoggingMiddleware)
    logger.info("Middleware registered")

    logger.info("Registering API routers")
    app.include_router(api_router)
    logger.info("Service API routers registered")

    logger.info("Registering exception handlers")
    register_exception_handlers(app)
    logger.info("Exception handlers registered")

    return app
