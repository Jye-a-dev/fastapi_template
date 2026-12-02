from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.common.logger import get_logger
from src.common.responses import ApiResponse

logger = get_logger("exceptions")


def _extract_request_id(request: Request) -> str | None:
    return getattr(request.state, "request_id", None)


async def http_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Format FastAPI HTTPException into unified ApiResponse."""
    http_exc = exc if isinstance(exc, HTTPException) else HTTPException(status_code=500)
    payload = ApiResponse[None](
        success=False,
        message=str(http_exc.detail),
        data=None,
        request_id=_extract_request_id(request),
    )
    return JSONResponse(
        status_code=http_exc.status_code,
        content=payload.model_dump(mode="json"),
        headers=dict(http_exc.headers) if http_exc.headers else None,
    )


async def validation_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Format Pydantic/FastAPI request validation errors into unified ApiResponse."""
    details: list[dict[str, object]] = []
    if isinstance(exc, RequestValidationError):
        details = [
            {
                "loc": list(err.get("loc", ())),
                "msg": err.get("msg", "Validation error"),
                "type": err.get("type", "value_error"),
            }
            for err in exc.errors()
        ]
    payload = ApiResponse[list[dict[str, object]]](
        success=False,
        message="Validation error",
        data=details,
        request_id=_extract_request_id(request),
    )
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=payload.model_dump(mode="json"),
    )


async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Catch-all handler for unexpected server errors."""
    logger.exception("Unhandled server exception", exc_info=exc)
    payload = ApiResponse[None](
        success=False,
        message="Internal server error",
        data=None,
        request_id=_extract_request_id(request),
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=payload.model_dump(mode="json"),
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register global exception handlers on the FastAPI application."""
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, unhandled_exception_handler)
