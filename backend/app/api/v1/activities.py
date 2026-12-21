from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.db.database import get_db
from app.models import User
from app.schemas.activities import ActivityResponse
from app.service.activity_service import activity_service

router = APIRouter(prefix="/tasks/{task_id}/activities", tags=["Task Activities"])


@router.get("", response_model=list[ActivityResponse])
def get_task_activities(task_id: int, limit: int = Query(default=20, ge=1, le=100),
                        db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return activity_service.get_task_activities(db, task_id, user.id, limit)
