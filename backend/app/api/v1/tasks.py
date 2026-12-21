from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.db.database import get_db
from app.models import User
from app.models.enums import TaskStatus, TaskPriority
from app.schemas.tasks import TaskCreate, TaskUpdate, TaskResponse, TaskPageResponse
from app.service.task_service import task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=TaskResponse, status_code=201)
def create_task(data: TaskCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return task_service.create_task(db, data, user.id)


@router.get("", response_model=TaskPageResponse)
@router.get("/search", response_model=TaskPageResponse)
def search_tasks(
    search: str | None = Query(default=None, max_length=150),
    task_status: TaskStatus | None = None, priority: TaskPriority | None = None,
    page: int = Query(default=1, ge=1), page_size: int = Query(default=20, ge=1, le=100),
    sort_by: str = Query(default="created_at", pattern="^(created_at|due_date|title|priority|status)$"),
    sort_order: str = Query(default="desc", pattern="^(asc|desc)$"),
    db: Session = Depends(get_db), user: User = Depends(get_current_user),
):
    return task_service.search_tasks(db, user.id, search=search, task_status=task_status,
        priority=priority, page=page, page_size=page_size, sort_by=sort_by, sort_order=sort_order)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return task_service.get_task_by_id(db, task_id, user.id)


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, data: TaskUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return task_service.update_task(db, task_id, data, user.id)


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    task_service.delete_task(db, task_id, user.id)
