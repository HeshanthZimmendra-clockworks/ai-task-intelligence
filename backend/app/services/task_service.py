
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.task_repository import task_repository
from app.schemas.tasks import TaskCreate, TaskUpdate


class TaskService:

    def create_task(self, db: Session, task_data: TaskCreate):
        return task_repository.create(db, task_data)

    def get_all_tasks(self, db: Session):
        return task_repository.get_all(db)

    def get_task_by_id(self, db: Session, task_id: int):

        task = task_repository.get_by_id(db, task_id)

        if task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found"
            )

        return task

    def update_task(
        self,
        db: Session,
        task_id: int,
        task_data: TaskUpdate
    ):

        task = self.get_task_by_id(db, task_id)

        return task_repository.update(db, task, task_data)

    def delete_task(self, db: Session, task_id: int):

        task = self.get_task_by_id(db, task_id)

        task_repository.delete(db, task)

        return {
            "message": f"Task {task_id} deleted successfully"
        }


task_service = TaskService()
