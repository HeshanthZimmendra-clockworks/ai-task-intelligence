from pydantic import BaseModel

from app.models.enums import TaskPriority, TaskStatus


class DashboardSummary(BaseModel):
    total_tasks: int
    todo_tasks: int
    in_progress_tasks: int
    blocked_tasks: int
    completed_tasks: int
    cancelled_tasks: int
    overdue_tasks: int
    unresolved_blockers: int
    completion_rate: float
    average_progress: float


class StatusBreakdown(BaseModel):
    status: TaskStatus
    count: int


class PriorityBreakdown(BaseModel):
    priority: TaskPriority
    count: int
