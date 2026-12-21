from sqlalchemy import Index

from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Text,
    Boolean,
    DateTime,
    ForeignKey,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class TaskBlocker(Base):

    __tablename__ = "task_blockers"
    __table_args__ = (
        Index('idx_task_blockers_task_id', 'task_id'),
        Index('ix_blockers_task_resolved', 'task_id', 'is_resolved'),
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

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    is_resolved: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    resolved_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    task = relationship(
        "Task",
        back_populates="blockers"
    )
