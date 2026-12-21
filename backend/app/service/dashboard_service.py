from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models import Task
from app.models.enums import TaskPriority, TaskStatus
from app.repositories.dashboard_repository import dashboard_repository
from app.schemas.dashboard import DashboardSummary


class DashboardService:
    def summary(self, db: Session, user_id: int) -> DashboardSummary:
        counts = dashboard_repository.status_counts(db, user_id)
        total = sum(counts.values())
        completed = counts.get(TaskStatus.COMPLETED, 0)
        return DashboardSummary(
            total_tasks=total,
            todo_tasks=counts.get(TaskStatus.TODO, 0),
            in_progress_tasks=counts.get(TaskStatus.IN_PROGRESS, 0),
            blocked_tasks=counts.get(TaskStatus.BLOCKED, 0),
            completed_tasks=completed,
            cancelled_tasks=counts.get(TaskStatus.CANCELLED, 0),
            overdue_tasks=dashboard_repository.overdue(
                db, user_id, datetime.now(timezone.utc)
            ).count(),
            unresolved_blockers=dashboard_repository.unresolved_blockers(db, user_id),
            completion_rate=round(completed * 100 / total, 2) if total else 0,
            average_progress=round(dashboard_repository.average_progress(db, user_id), 2),
        )

    def status_breakdown(self, db: Session, user_id: int):
        counts = dashboard_repository.status_counts(db, user_id)
        return [{"status": status, "count": counts.get(status, 0)} for status in TaskStatus]

    def priority_breakdown(self, db: Session, user_id: int):
        counts = dashboard_repository.priority_counts(db, user_id)
        return [{"priority": priority, "count": counts.get(priority, 0)} for priority in TaskPriority]

    def overdue(self, db: Session, user_id: int, page: int, page_size: int):
        query = dashboard_repository.overdue(db, user_id, datetime.now(timezone.utc))
        total = query.count()
        return {
            "items": query.order_by(Task.due_date.asc(), Task.id.asc()).offset(
                (page - 1) * page_size
            ).limit(page_size).all(),
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": (total + page_size - 1) // page_size,
        }

    def recent_activities(self, db: Session, user_id: int, limit: int):
        return dashboard_repository.recent_activities(db, user_id, limit)


dashboard_service = DashboardService()
