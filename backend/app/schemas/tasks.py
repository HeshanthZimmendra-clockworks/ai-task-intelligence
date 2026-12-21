from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import TaskPriority, TaskStatus


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str | None = None

    priority: TaskPriority = TaskPriority.MEDIUM
    status: TaskStatus = TaskStatus.TODO

    progress_percentage: int = Field(
        default=0,
        ge=0,
        le=100
    )

    due_date: datetime | None = None


class TaskUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=150
    )

    description: str | None = None
    priority: TaskPriority | None = None
    status: TaskStatus | None = None

    progress_percentage: int | None = Field(
        default=None,
        ge=0,
        le=100
    )

    due_date: datetime | None = None


class TaskResponse(BaseModel):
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

    model_config = ConfigDict(from_attributes=True)