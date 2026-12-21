"""Create core tables on empty databases; preserve existing legacy tables."""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001_core_baseline"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    bind = op.get_bind()
    status = postgresql.ENUM("TODO", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED",
                             name="task_status", schema="public", create_type=False)
    priority = postgresql.ENUM("LOW", "MEDIUM", "HIGH", "URGENT",
                               name="task_priority", schema="public", create_type=False)
    status.create(bind, checkfirst=True)
    priority.create(bind, checkfirst=True)
    existing = set(sa.inspect(bind).get_table_names(schema="public"))
    def identifier():
        return sa.Column("id", sa.BigInteger(), primary_key=True, autoincrement=True)
    def timestamp(name):
        return sa.Column(name, sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now())
    def task_fk():
        return sa.Column("task_id", sa.BigInteger(), sa.ForeignKey("public.tasks.id", ondelete="CASCADE"), nullable=False)
    if "tasks" not in existing:
        op.create_table("tasks", identifier(),
            sa.Column("title", sa.String(150), nullable=False), sa.Column("description", sa.Text()),
            sa.Column("priority", priority, nullable=False, server_default="MEDIUM"),
            sa.Column("status", status, nullable=False, server_default="TODO"),
            sa.Column("progress_percentage", sa.SmallInteger(), nullable=False, server_default="0"),
            sa.Column("due_date", sa.DateTime(timezone=True)),
            sa.Column("started_at", sa.DateTime(timezone=True)),
            sa.Column("completed_at", sa.DateTime(timezone=True)),
            timestamp("created_at"), timestamp("updated_at"), schema="public")
    if "task_blockers" not in existing:
        op.create_table("task_blockers", identifier(), task_fk(),
            sa.Column("description", sa.Text(), nullable=False),
            sa.Column("is_resolved", sa.Boolean(), nullable=False, server_default=sa.false()),
            timestamp("created_at"), sa.Column("resolved_at", sa.DateTime(timezone=True)), schema="public")
    if "task_activity_logs" not in existing:
        op.create_table("task_activity_logs", identifier(), task_fk(),
            sa.Column("activity_type", sa.String(50), nullable=False),
            sa.Column("old_value", sa.Text()), sa.Column("new_value", sa.Text()),
            sa.Column("description", sa.Text()), timestamp("created_at"), schema="public")
    if "task_ai_insights" not in existing:
        op.create_table("task_ai_insights", identifier(), task_fk(),
            sa.Column("insight_type", sa.String(50), nullable=False),
            sa.Column("insight", sa.Text(), nullable=False), sa.Column("model_name", sa.String(100)),
            timestamp("created_at"), schema="public")


def downgrade():
    raise RuntimeError("Destructive downgrade disabled; restore an audited backup instead")
