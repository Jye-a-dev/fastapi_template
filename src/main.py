import sys
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.common.exceptions import register_exception_handlers
from src.common.logger import configure_logging, get_logger
from src.common.middleware import (
    InMemoryRateLimitMiddleware,
    RequestIDAndLoggingMiddleware,
    SecurityHeadersMiddleware,
)
from src.config.env import settings
from src.modules.example import router as example_router
from src.modules.health import router as health_router

logger = get_logger("app")


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Application startup and shutdown lifecycle handler."""
    configure_logging()
    logger.info(
        "Application starting",
        extra={
            "extra_data": {
                "app_name": settings.APP_NAME,
                "version": settings.APP_VERSION,
                "environment": settings.APP_ENV,
                "port": settings.PORT,
            }
        },
    )
    yield
    logger.info("Application shutting down")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    application = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description=(
            "Production-ready FastAPI template with OpenAPI 3.1, "
            "JWT Bearer auth, and structured logging."
        ),
        openapi_url="/openapi.json",
        docs_url=settings.SWAGGER_PATH,
        redoc_url=None,
        lifespan=lifespan,
        swagger_ui_parameters={"persistAuthorization": True},
    )

    # Middleware stack (last added executes first on incoming requests)
    application.add_middleware(
        InMemoryRateLimitMiddleware,
        max_requests=settings.RATE_LIMIT_REQUESTS,
        window_seconds=settings.RATE_LIMIT_WINDOW_SECONDS,
    )
    application.add_middleware(SecurityHeadersMiddleware)
    application.add_middleware(RequestIDAndLoggingMiddleware)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=settings.CORS_ORIGIN != "*",
        allow_methods=["*"],
        allow_headers=["*"],
    )

    register_exception_handlers(application)

    @application.get("/docs-json", include_in_schema=False)
    async def openapi_docs_json() -> JSONResponse:
        """Serve OpenAPI 3.1 JSON specification at /docs-json."""
        return JSONResponse(content=application.openapi())

    application.include_router(health_router, prefix=settings.API_PREFIX)
    application.include_router(example_router, prefix=settings.API_PREFIX)

    return application


app: FastAPI = create_app()


if __name__ == "__main__":
    use_reload = "--reload" in sys.argv or (
        "--no-reload" not in sys.argv and settings.APP_ENV == "development"
    )
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=settings.PORT,
        reload=use_reload,
    )
