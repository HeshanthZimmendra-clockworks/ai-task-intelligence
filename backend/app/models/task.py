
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

from app.db.base import Base

from app.models.enums import TaskStatus, TaskPriority


task_status_enum = ENUM(
    TaskStatus,
    name="task_status",
    create_type=False,
    values_callable=lambda enum_cls: [
        item.value for item in enum_cls
    ]
)


task_priority_enum = ENUM(
    TaskPriority,
    name="task_priority",
    create_type=False,
    values_callable=lambda enum_cls: [
        item.value for item in enum_cls
    ]
)


class Task(Base):

    __tablename__ = "tasks"
    __table_args__ = {"schema": "public"}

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
        passive_deletes=True
    )

    activity_logs = relationship(
        "TaskActivityLog",
        back_populates="task",
        passive_deletes=True
    )

    ai_insights = relationship(
        "TaskAIInsight",
        back_populates="task",
        passive_deletes=True
    )

