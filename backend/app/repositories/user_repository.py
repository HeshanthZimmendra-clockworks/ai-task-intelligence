
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:

    def get_by_google_id(
        self,
        db: Session,
        google_id: str
    ) -> User | None:

        return (
            db.query(User)
            .filter(User.google_id == google_id)
            .first()
        )

    def get_by_email(
        self,
        db: Session,
        email: str
    ) -> User | None:

        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    def create(
        self,
        db: Session,
        user_data: dict
    ) -> User:

        user = User(**user_data)

        db.add(user)
        db.commit()
        db.refresh(user)

        return user


user_repository = UserRepository()
