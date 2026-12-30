from datetime import datetime, timedelta, timezone
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.admin_security import create_admin_token, hash_password, verify_password
from app.core.dependencies import get_current_admin
from app.db.database import get_db
from app.models import Admin, User
from app.schemas.admin import (
    AccessDecision, AccessRequestPage, AccessRequestResponse,
    AdminLoginRequest, AdminResponse, AdminTokenResponse,
)

router = APIRouter(prefix="/admin", tags=["Administration"])
# Unknown accounts still perform the same password derivation.
_DUMMY_HASH = hash_password("unused-dummy-password")


@router.post("/login", response_model=AdminTokenResponse)
def login(data: AdminLoginRequest, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.email == data.email.strip().lower()).with_for_update().first()
    valid = verify_password(data.password, admin.password_hash if admin else _DUMMY_HASH)
    now = datetime.now(timezone.utc)
    locked = admin is not None and admin.locked_until is not None and admin.locked_until.replace(tzinfo=timezone.utc) > now
    if admin is None or not admin.is_active or locked or not valid:
        if admin is not None and admin.is_active and not locked:
            admin.failed_attempts += 1
            if admin.failed_attempts >= 5:
                admin.locked_until = now + timedelta(minutes=15)
                admin.failed_attempts = 0
        db.commit()
        raise HTTPException(401, "Invalid admin credentials or temporarily locked account. After repeated failures, wait 15 minutes.")
    admin.failed_attempts = 0
    admin.locked_until = None
    # Capture the version while holding the row lock. A concurrent password reset
    # must invalidate this token rather than letting an old password mint a new version.
    token = create_admin_token(admin)
    db.commit()
    return {"access_token": token, "admin": admin}


@router.get("/me", response_model=AdminResponse)
def me(admin: Admin = Depends(get_current_admin)):
    return admin


@router.get("/users", response_model=AccessRequestPage)
def users(
    status: Literal["pending", "approved", "rejected"] | None = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    query = db.query(User)
    if status:
        query = query.filter(User.approval_status == status)
    total = query.count()
    items = query.order_by(User.created_at.asc(), User.id.asc()).offset((page - 1) * page_size).limit(page_size).all()
    return {"items": items, "total": total, "page": page, "page_size": page_size}


@router.patch("/users/{user_id}/decision", response_model=AccessRequestResponse)
def decide(user_id: int, data: AccessDecision, admin: Admin = Depends(get_current_admin), db: Session = Depends(get_db)):
    # Atomic compare-and-set: two administrators cannot overwrite a final decision.
    updated = db.query(User).filter(User.id == user_id, User.approval_status == "pending").update({
        "approval_status": data.approval_status, "reviewed_by": admin.id,
        "reviewed_at": datetime.now(timezone.utc),
    }, synchronize_session=False)
    if not updated:
        db.rollback()
        if db.get(User, user_id) is None:
            raise HTTPException(404, "User not found")
        raise HTTPException(409, "This request already has a final decision and cannot be changed.")
    db.commit()
    db.expire_all()
    return db.get(User, user_id)
