from sqlalchemy import Index

from datetime import datetime

from sqlalchemy import (
    BigInteger,
    String,
    Text,
    DateTime,
    ForeignKey,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class TaskActivityLog(Base):

    __tablename__ = "task_activity_logs"
    __table_args__ = (
        Index('idx_task_activity_task_id', 'task_id'),
        Index('ix_activities_task_created', 'task_id', 'created_at', 'id'),
        {"schema": "public"},
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    task_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("public.tasks.id", ondelete="CASCADE"),
        nullable=False
    )

    activity_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    old_value: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    new_value: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    task = relationship(
        "Task",
        back_populates="activity_logs"
    )
