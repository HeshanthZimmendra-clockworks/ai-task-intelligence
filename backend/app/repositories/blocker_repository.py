
from sqlalchemy.orm import Session

from app.models.task_blocker import TaskBlocker


class BlockerRepository:

    def create(
        self,
        db: Session,
        task_id: int,
        description: str
    ) -> TaskBlocker:

        blocker = TaskBlocker(
            task_id=task_id,
            description=description
        )

        db.add(blocker)
        db.commit()
        db.refresh(blocker)

        return blocker

    def get_all_by_task(
        self,
        db: Session,
        task_id: int
    ) -> list[TaskBlocker]:

        return (
            db.query(TaskBlocker)
            .filter(TaskBlocker.task_id == task_id)
            .order_by(TaskBlocker.created_at.desc())
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        task_id: int,
        blocker_id: int
    ) -> TaskBlocker | None:

        return (
            db.query(TaskBlocker)
            .filter(
                TaskBlocker.id == blocker_id,
                TaskBlocker.task_id == task_id
            )
            .first()
        )

    def update(
        self,
        db: Session,
        blocker: TaskBlocker,
        is_resolved: bool
    ) -> TaskBlocker:

        blocker.is_resolved = is_resolved
        db.commit()
        db.refresh(blocker)

        return blocker

    def delete(
        self,
        db: Session,
        blocker: TaskBlocker
    ) -> None:

        db.delete(blocker)
        db.commit()


blocker_repository = BlockerRepository()
