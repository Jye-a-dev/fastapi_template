import time

from fastapi import APIRouter, Request
from pydantic import BaseModel, ConfigDict

from src.common.responses import ApiResponse
from src.config.env import settings

router = APIRouter(tags=["Health"])

_START_TIME = time.monotonic()


class HealthData(BaseModel):
    """Health check payload."""

    model_config = ConfigDict(from_attributes=True)

    status: str
    environment: str
    version: str
    uptime_seconds: float


@router.get(
    "/health",
    response_model=ApiResponse[HealthData],
    summary="Health check",
    description="Returns service health status, environment, version, and uptime.",
)
async def health_check(request: Request) -> ApiResponse[HealthData]:
    """Return current application health status."""
    uptime = round(time.monotonic() - _START_TIME, 2)
    return ApiResponse[HealthData](
        success=True,
        message="Service is healthy",
        data=HealthData(
            status="ok",
            environment=settings.APP_ENV,
            version=settings.APP_VERSION,
            uptime_seconds=uptime,
        ),
        request_id=getattr(request.state, "request_id", None),
    )
