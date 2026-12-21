
from sqlalchemy.orm import Session

from app.models.task import Task
from app.schemas.tasks import TaskCreate, TaskUpdate


class TaskRepository:

    def create(self, db: Session, task_data: TaskCreate) -> Task:
        task = Task(**task_data.model_dump())

        db.add(task)
        db.commit()
        db.refresh(task)

        return task

    def get_all(self, db: Session) -> list[Task]:
        return (
            db.query(Task)
            .order_by(Task.created_at.desc())
            .all()
        )

    def get_by_id(self, db: Session, task_id: int) -> Task | None:
        return (
            db.query(Task)
            .filter(Task.id == task_id)
            .first()
        )

    def update(
        self,
        db: Session,
        task: Task,
        task_data: TaskUpdate
    ) -> Task:

        update_data = task_data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(task, field, value)

        db.commit()
        db.refresh(task)

        return task

    def delete(self, db: Session, task: Task) -> None:
        db.delete(task)
        db.commit()


task_repository = TaskRepository()
