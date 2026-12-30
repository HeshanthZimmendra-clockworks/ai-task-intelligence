from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.security import verify_google_token, create_access_token, GoogleUnavailableError
from app.models import User
from app.repositories.user_repository import user_repository


class AuthService:
    def google_login(self, db: Session, credential: str):
        try:
            info = verify_google_token(credential)
        except ValueError:
            raise HTTPException(401, "Invalid Google authentication", headers={"WWW-Authenticate": "Bearer"})
        except GoogleUnavailableError:
            raise HTTPException(503, "Google authentication temporarily unavailable")
        user = user_repository.get_by_google_id(db, info["sub"])
        if user is not None and not user.is_active:
            raise HTTPException(403, "User account is inactive")
        owner = user_repository.get_by_email(db, info["email"])
        if owner is not None and (user is None or owner.id != user.id):
            raise HTTPException(409, "Email already belongs to another account")
        try:
            if user is None:
                user = User(google_id=info["sub"], email=info["email"], is_active=True)
                db.add(user)
            user.email = info["email"]
            user.full_name = (info.get("name") or "Google User")[:150]
            picture = info.get("picture")
            user.profile_picture = picture if picture and len(picture) <= 500 else None
            db.commit()
            db.refresh(user)
        except IntegrityError:
            db.rollback()
            raise HTTPException(409, "Account changed concurrently; retry login")
        except Exception:
            db.rollback()
            raise
        if user.approval_status == "pending":
            raise HTTPException(403, "Your access request has been submitted and is awaiting admin approval. Sign in again after approval.")
        if user.approval_status != "approved":
            raise HTTPException(403, "Your access request has been rejected. You cannot sign in to this application.")
        return {"access_token": create_access_token(user.id), "token_type": "bearer", "user": user}


auth_service = AuthService()
