from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ExampleCreate(BaseModel):
    """Payload for creating a new example."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    name: str = Field(..., min_length=1, max_length=120, examples=["Sample Item"])
    description: str | None = Field(
        default=None,
        max_length=500,
        examples=["Detailed description of the sample item."],
    )
    is_active: bool = Field(default=True, examples=[True])


class ExampleUpdate(BaseModel):
    """Payload for partially updating an existing example."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    is_active: bool | None = None


class ExampleResponse(BaseModel):
    """Serialized example resource."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
