from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import Task, TaskActivityLog, TaskBlocker
from app.models.enums import TaskStatus


class DashboardRepository:
    def tasks(self, db: Session, user_id: int):
        return db.query(Task).filter(Task.user_id == user_id)

    def overdue(self, db: Session, user_id: int, now: datetime):
        return self.tasks(db, user_id).filter(
            Task.due_date < now,
            Task.status.notin_([TaskStatus.COMPLETED, TaskStatus.CANCELLED]),
        )

    def status_counts(self, db: Session, user_id: int):
        return dict(db.query(Task.status, func.count(Task.id)).filter(
            Task.user_id == user_id
        ).group_by(Task.status).all())

    def priority_counts(self, db: Session, user_id: int):
        return dict(db.query(Task.priority, func.count(Task.id)).filter(
            Task.user_id == user_id
        ).group_by(Task.priority).all())

    def average_progress(self, db: Session, user_id: int) -> float:
        return float(db.query(func.avg(Task.progress_percentage)).filter(
            Task.user_id == user_id
        ).scalar() or 0)

    def unresolved_blockers(self, db: Session, user_id: int) -> int:
        return db.query(TaskBlocker).join(
            Task, Task.id == TaskBlocker.task_id
        ).filter(Task.user_id == user_id, TaskBlocker.is_resolved.is_(False)).count()

    def recent_activities(self, db: Session, user_id: int, limit: int):
        return db.query(TaskActivityLog).join(
            Task, Task.id == TaskActivityLog.task_id
        ).filter(Task.user_id == user_id).order_by(
            TaskActivityLog.created_at.desc(), TaskActivityLog.id.desc()
        ).limit(limit).all()


dashboard_repository = DashboardRepository()
