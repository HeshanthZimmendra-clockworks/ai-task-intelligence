from sqlalchemy.orm import Session

from app.models.task_activity_log import TaskActivityLog


class ActivityRepository:

    def get_by_task(
        self,
        db: Session,
        task_id: int,
        limit: int = 20
    ) -> list[TaskActivityLog]:

        return (
            db.query(TaskActivityLog)
            .filter(TaskActivityLog.task_id == task_id)
            .order_by(
                TaskActivityLog.created_at.desc(),
                TaskActivityLog.id.desc()
            )
            .limit(limit)
            .all()
        )


activity_repository = ActivityRepository()