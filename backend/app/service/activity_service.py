from sqlalchemy.orm import Session
from app.repositories.activity_repository import activity_repository
from app.service.task_service import task_service


class ActivityService:
    def get_task_activities(self, db: Session, task_id: int, user_id: int, limit: int = 20):
        task_service.get_task_by_id(db, task_id, user_id)
        return activity_repository.get_by_task(db, task_id, limit)


activity_service = ActivityService()
