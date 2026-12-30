import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.db.database import get_db
from app.models.user import User


bearer = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    unauthorized = HTTPException(
        status_code=401,
        detail="Invalid or missing authentication token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if credentials is None:
        raise unauthorized
    try:
        payload = decode_access_token(credentials.credentials)
        if payload.get("purpose", "user") != "user":
            raise unauthorized
        if "exp" not in payload:
            raise unauthorized
        user_id = int(payload["sub"])
        if user_id <= 0:
            raise unauthorized
    except (jwt.InvalidTokenError, KeyError, TypeError, ValueError):
        raise unauthorized
    user = db.get(User, user_id)
    if user is None:
        raise unauthorized
    if not user.is_active:
        raise HTTPException(status_code=403, detail="User account is inactive")
    if user.approval_status != "approved":
        raise HTTPException(status_code=403, detail="Your access request is awaiting admin approval." if user.approval_status == "pending" else "Your access request has been rejected.")
    return user


def get_current_admin(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
):
    from app.models.admin import Admin
    unauthorized = HTTPException(401, "Invalid or missing admin session", headers={"WWW-Authenticate": "Bearer"})
    if credentials is None:
        raise unauthorized
    try:
        payload = decode_access_token(credentials.credentials)
        if payload.get("purpose") != "admin":
            raise unauthorized
        admin = db.get(Admin, int(payload["sub"]))
        if admin is None or not admin.is_active or payload.get("version") != admin.token_version:
            raise unauthorized
        return admin
    except (jwt.InvalidTokenError, KeyError, TypeError, ValueError):
        raise unauthorized
