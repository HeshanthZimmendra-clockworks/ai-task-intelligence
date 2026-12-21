
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BlockerCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    description: str = Field(
        min_length=1,
        max_length=2000
    )


class BlockerUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    is_resolved: bool


class BlockerResponse(BaseModel):

    id: int
    task_id: int
    description: str
    is_resolved: bool
    created_at: datetime
    resolved_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
