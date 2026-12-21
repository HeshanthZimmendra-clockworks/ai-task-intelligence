from sqlalchemy import Index

from datetime import datetime

from sqlalchemy import (
    BigInteger,
    String,
    Text,
    SmallInteger,
    DateTime,
    func
)

from sqlalchemy.dialects.postgresql import ENUM

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql.schema import ForeignKey

from app.db.base import Base

from app.models.enums import TaskStatus, TaskPriority


task_status_enum = ENUM(
    TaskStatus,
    name="task_status",
    schema="public",
    create_type=False,
    values_callable=lambda enum_cls: [
        item.value for item in enum_cls
    ]
)


task_priority_enum = ENUM(
    TaskPriority,
    name="task_priority",
    schema="public",
    create_type=False,
    values_callable=lambda enum_cls: [
        item.value for item in enum_cls
    ]
)


class Task(Base):

    __tablename__ = "tasks"
    __table_args__ = (
        Index('idx_tasks_created_at', 'created_at'),
        Index('idx_tasks_due_date', 'due_date'),
        Index('idx_tasks_priority', 'priority'),
        Index('idx_tasks_status', 'status'),
        Index('ix_tasks_owner_created', 'user_id', 'created_at', 'id'),
        Index('ix_tasks_owner_due', 'user_id', 'due_date', 'id'),
        Index('ix_tasks_owner_status', 'user_id', 'status'),
        Index('ix_tasks_owner_priority', 'user_id', 'priority'),
        {"schema": "public"},
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    priority: Mapped[TaskPriority] = mapped_column(
        task_priority_enum,
        nullable=False,
        default=TaskPriority.MEDIUM
    )

    status: Mapped[TaskStatus] = mapped_column(
        task_status_enum,
        nullable=False,
        default=TaskStatus.TODO
    )

    progress_percentage: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        default=0
    )

    due_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    blockers = relationship(
        "TaskBlocker",
        back_populates="task",
        passive_deletes="all"
    )

    activity_logs = relationship(
        "TaskActivityLog",
        back_populates="task",
        passive_deletes="all"
    )

    ai_insights = relationship(
        "TaskAIInsight",
        back_populates="task",
        passive_deletes="all"
    )

    user_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("public.users.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )


    user = relationship(
        "User",
        back_populates="tasks"
    )
