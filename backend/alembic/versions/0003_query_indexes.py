"""Add query indexes without removing any legacy indexes or records."""
from alembic import op

revision = "0003_query_indexes"
down_revision = "5fd05c8a0bef"
branch_labels = None
depends_on = None


def upgrade():
    for name, table, columns in (
        ("ix_tasks_owner_created", "tasks", "user_id, created_at, id"),
        ("ix_tasks_owner_due", "tasks", "user_id, due_date, id"),
        ("ix_tasks_owner_status", "tasks", "user_id, status"),
        ("ix_tasks_owner_priority", "tasks", "user_id, priority"),
        ("ix_blockers_task_resolved", "task_blockers", "task_id, is_resolved"),
        ("ix_activities_task_created", "task_activity_logs", "task_id, created_at, id"),
    ):
        op.execute(f"CREATE INDEX IF NOT EXISTS {name} ON public.{table} ({columns})")


def downgrade():
    raise RuntimeError("Downgrade disabled; indexes can be reviewed individually")
