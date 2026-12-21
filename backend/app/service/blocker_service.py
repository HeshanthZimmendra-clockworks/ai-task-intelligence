from datetime import datetime, timezone
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models import TaskBlocker
from app.repositories.blocker_repository import blocker_repository
from app.service.task_service import task_service, activity


class BlockerService:
    def create_blocker(self, db: Session, task_id: int, description: str, user_id: int):
        task_service.get_task_by_id(db, task_id, user_id)
        try:
            blocker = TaskBlocker(task_id=task_id, description=description)
            db.add(blocker)
            db.flush()
            activity(db, task_id, "BLOCKER_CREATED", new=description)
            db.commit()
            db.refresh(blocker)
            return blocker
        except Exception:
            db.rollback()
            raise

    def get_blockers(self, db: Session, task_id: int, user_id: int):
        task_service.get_task_by_id(db, task_id, user_id)
        return blocker_repository.get_all_by_task(db, task_id)

    def get_blocker(self, db: Session, task_id: int, blocker_id: int, user_id: int):
        task_service.get_task_by_id(db, task_id, user_id)
        blocker = blocker_repository.get_by_id(db, task_id, blocker_id)
        if blocker is None:
            raise HTTPException(404, "Blocker not found")
        return blocker

    def update_blocker(self, db: Session, task_id: int, blocker_id: int, is_resolved: bool, user_id: int):
        blocker = self.get_blocker(db, task_id, blocker_id, user_id)
        try:
            if blocker.is_resolved != is_resolved:
                activity(db, task_id, "BLOCKER_RESOLVED" if is_resolved else "BLOCKER_REOPENED",
                         blocker.is_resolved, is_resolved, blocker.description)
                blocker.is_resolved = is_resolved
                blocker.resolved_at = datetime.now(timezone.utc) if is_resolved else None
            db.commit()
            db.refresh(blocker)
            return blocker
        except Exception:
            db.rollback()
            raise

    def delete_blocker(self, db: Session, task_id: int, blocker_id: int, user_id: int):
        blocker = self.get_blocker(db, task_id, blocker_id, user_id)
        try:
            activity(db, task_id, "BLOCKER_DELETED", old=blocker.description)
            db.delete(blocker)
            db.commit()
        except Exception:
            db.rollback()
            raise


blocker_service = BlockerService()
