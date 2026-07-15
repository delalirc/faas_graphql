"""FastAPI exception handlers for error responses."""

from app.config import SERVICE_NAME
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from app.utils import logger
from app.utils.misc.exceptions import CustomBaseException


async def http_exception_handler(_: Request, exc: HTTPException) -> JSONResponse:
    """Handle HTTP exceptions."""
    logger.error(f"HTTP exception: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": f"HTTP {exc.status_code}", "message": exc.detail},
    )


async def validation_exception_handler(
    _: Request, exc: RequestValidationError
) -> JSONResponse:
    """Handle request validation errors."""
    logger.error(f"Validation error: {exc.errors()}")
    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation error",
            "message": "Invalid request parameters",
            "details": exc.errors(),
        },
    )


async def service_error_exception_handler(
    _: Request, exc: CustomBaseException
) -> JSONResponse:
    """Handle ServiceError exceptions."""
    logger.error(f"{SERVICE_NAME} error: {exc}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.error,
            "message": exc.message,
        },
    )


async def general_exception_handler(_: Request, exc: Exception) -> JSONResponse:
    """Handle unexpected errors."""
    logger.error(f"Unexpected error: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "An unexpected error occurred.",
            "message": "We apologize for the inconvenience. Our team has been notified of the issue and is working to resolve it.",
        },
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register all exception handlers with the FastAPI application."""
    app.add_exception_handler(HTTPException, http_exception_handler)  # type: ignore
    app.add_exception_handler(
        RequestValidationError,
        validation_exception_handler,  # type: ignore
    )  # type: ignore
    app.add_exception_handler(
        CustomBaseException,
        service_error_exception_handler,  # type: ignore
    )  # type: ignore
    app.add_exception_handler(Exception, general_exception_handler)  # type: ignore
