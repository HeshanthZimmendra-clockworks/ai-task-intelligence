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


class TaskAIInsight(Base):

    __tablename__ = "task_ai_insights"
    __table_args__ = (
        Index('idx_task_ai_insights_task_id', 'task_id'),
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

    insight_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    insight: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    model_name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    task = relationship(
        "Task",
        back_populates="ai_insights"
    )
