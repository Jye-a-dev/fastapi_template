from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field


class ApiResponse[T](BaseModel):
    """Unified API response envelope."""

    model_config = ConfigDict(from_attributes=True)

    success: bool = True
    message: str = "Success"
    data: T | None = None
    request_id: str | None = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
