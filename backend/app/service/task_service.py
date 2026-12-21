from datetime import datetime, timezone
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models import Task, TaskActivityLog
from app.models.enums import TaskStatus
from app.repositories.task_repository import task_repository
from app.schemas.tasks import TaskCreate, TaskUpdate


def activity(db: Session, task_id: int, kind: str, old=None, new=None, description=None):
    def text(value):
        if value is None:
            return None
        if isinstance(value, datetime):
            return value.isoformat()
        return str(getattr(value, "value", value))
    db.add(TaskActivityLog(task_id=task_id, activity_type=kind,
                           old_value=text(old), new_value=text(new), description=description))


class TaskService:
    def get_task_by_id(self, db: Session, task_id: int, user_id: int):
        task = task_repository.get_by_id(db, task_id, user_id)
        if task is None:
            raise HTTPException(404, "Task not found")
        return task

    def normalize(self, task: Task, values: dict):
        now = datetime.now(timezone.utc)
        status = values.get("status", task.status or TaskStatus.TODO)
        progress = values.get("progress_percentage", task.progress_percentage or 0)
        # Explicit status wins. Progress alone reaching 100 completes a task;
        # reducing a completed task's progress reopens it.
        if "status" not in values and "progress_percentage" in values:
            if progress == 100:
                status = TaskStatus.COMPLETED
            elif task.status == TaskStatus.COMPLETED:
                status = TaskStatus.IN_PROGRESS
            elif progress > 0 and task.status in (None, TaskStatus.TODO):
                status = TaskStatus.IN_PROGRESS
        if status == TaskStatus.COMPLETED:
            progress = 100
            values["completed_at"] = task.completed_at or now
            values["started_at"] = task.started_at or now
        else:
            values["completed_at"] = None
            if status == TaskStatus.TODO:
                progress = 0
                values["started_at"] = None
            else:
                if status == TaskStatus.IN_PROGRESS:
                    values["started_at"] = task.started_at or now
                if progress == 100:
                    progress = 99
        values.update(status=status, progress_percentage=progress)
        return values

    def create_task(self, db: Session, task_data: TaskCreate, user_id: int):
        task = Task(user_id=user_id)
        for field, value in self.normalize(task, task_data.model_dump(exclude_unset=True)).items():
            setattr(task, field, value)
        try:
            db.add(task)
            db.flush()
            activity(db, task.id, "TASK_CREATED", new=task.title)
            db.commit()
            db.refresh(task)
            return task
        except Exception:
            db.rollback()
            raise

    def update_task(self, db: Session, task_id: int, task_data: TaskUpdate, user_id: int):
        task = self.get_task_by_id(db, task_id, user_id)
        values = task_data.model_dump(exclude_unset=True)
        if not values:
            return task
        values = self.normalize(task, values)
        try:
            for field, value in values.items():
                old = getattr(task, field)
                if old != value:
                    activity(db, task.id, field.upper(), old, value, f"Task {field} updated")
                    setattr(task, field, value)
            db.commit()
            db.refresh(task)
            return task
        except Exception:
            db.rollback()
            raise

    def delete_task(self, db: Session, task_id: int, user_id: int):
        task = self.get_task_by_id(db, task_id, user_id)
        try:
            db.delete(task)
            db.commit()
        except Exception:
            db.rollback()
            raise

    def search_tasks(self, db: Session, user_id: int, **kwargs):
        return task_repository.search_tasks(db, user_id, **kwargs)


task_service = TaskService()
