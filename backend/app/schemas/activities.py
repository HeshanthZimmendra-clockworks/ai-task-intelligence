from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ActivityResponse(BaseModel):

    id: int
    task_id: int
    activity_type: str
    old_value: str | None
    new_value: str | None
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)