from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.db.database import get_db
from app.models import User
from app.schemas.blockers import BlockerCreate, BlockerUpdate, BlockerResponse
from app.service.blocker_service import blocker_service

router = APIRouter(prefix="/tasks/{task_id}/blockers", tags=["Task Blockers"])


@router.post("", response_model=BlockerResponse, status_code=201)
def create_blocker(task_id: int, data: BlockerCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return blocker_service.create_blocker(db, task_id, data.description, user.id)


@router.get("", response_model=list[BlockerResponse])
def get_blockers(task_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return blocker_service.get_blockers(db, task_id, user.id)


@router.patch("/{blocker_id}", response_model=BlockerResponse)
def update_blocker(task_id: int, blocker_id: int, data: BlockerUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return blocker_service.update_blocker(db, task_id, blocker_id, data.is_resolved, user.id)


@router.delete("/{blocker_id}", status_code=204)
def delete_blocker(task_id: int, blocker_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    blocker_service.delete_blocker(db, task_id, blocker_id, user.id)
