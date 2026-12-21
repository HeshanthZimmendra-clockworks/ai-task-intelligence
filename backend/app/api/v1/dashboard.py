from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.activities import ActivityResponse
from app.schemas.dashboard import DashboardSummary, PriorityBreakdown, StatusBreakdown
from app.schemas.tasks import TaskPageResponse
from app.service.dashboard_service import dashboard_service


router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary", response_model=DashboardSummary)
def summary(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return dashboard_service.summary(db, user.id)


@router.get("/status-breakdown", response_model=list[StatusBreakdown])
def status_breakdown(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return dashboard_service.status_breakdown(db, user.id)


@router.get("/priority-breakdown", response_model=list[PriorityBreakdown])
def priority_breakdown(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return dashboard_service.priority_breakdown(db, user.id)


@router.get("/overdue", response_model=TaskPageResponse)
def overdue(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return dashboard_service.overdue(db, user.id, page, page_size)


@router.get("/activities", response_model=list[ActivityResponse])
def recent_activities(
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return dashboard_service.recent_activities(db, user.id, limit)
