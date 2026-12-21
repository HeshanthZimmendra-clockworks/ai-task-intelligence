"""Ensure fresh databases retain the same core indexes as legacy databases."""
from alembic import op

revision = "0004_core_indexes"
down_revision = "0003_query_indexes"
branch_labels = None
depends_on = None


def upgrade():
    for name, table, column in (
        ("idx_tasks_created_at", "tasks", "created_at"),
        ("idx_tasks_due_date", "tasks", "due_date"),
        ("idx_tasks_priority", "tasks", "priority"),
        ("idx_tasks_status", "tasks", "status"),
        ("idx_task_blockers_task_id", "task_blockers", "task_id"),
        ("idx_task_activity_task_id", "task_activity_logs", "task_id"),
        ("idx_task_ai_insights_task_id", "task_ai_insights", "task_id"),
    ):
        op.execute(f"CREATE INDEX IF NOT EXISTS {name} ON public.{table} ({column})")


def downgrade():
    raise RuntimeError("Downgrade disabled; indexes can be reviewed individually")
