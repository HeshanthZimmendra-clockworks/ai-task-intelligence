from datetime import datetime, timezone
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
from app.models.enums import TaskPriority, TaskStatus


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=150)
    description: str | None = Field(default=None, max_length=20000)
    priority: TaskPriority = TaskPriority.MEDIUM
    status: TaskStatus = TaskStatus.TODO
    progress_percentage: int = Field(default=0, ge=0, le=100)
    due_date: datetime | None = None

    @field_validator("due_date")
    @classmethod
    def utc_due_date(cls, value):
        if value is None:
            return None
        if value.tzinfo is None:
            raise ValueError("due_date must include a timezone")
        return value.astimezone(timezone.utc)


class TaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    title: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = Field(default=None, max_length=20000)
    priority: TaskPriority | None = None
    status: TaskStatus | None = None
    progress_percentage: int | None = Field(default=None, ge=0, le=100)
    due_date: datetime | None = None

    @model_validator(mode="after")
    def reject_required_nulls(self):
        for field in ("title", "priority", "status", "progress_percentage"):
            if field in self.model_fields_set and getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self

    @field_validator("due_date")
    @classmethod
    def utc_due_date(cls, value):
        return TaskCreate.utc_due_date(value)


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: str | None
    priority: TaskPriority
    status: TaskStatus
    progress_percentage: int
    due_date: datetime | None
    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime
    updated_at: datetime


class TaskPageResponse(BaseModel):
    items: list[TaskResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
