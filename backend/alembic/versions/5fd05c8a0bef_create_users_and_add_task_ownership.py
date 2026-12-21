"""Add users and nullable task ownership without touching legacy records.

The original generated migration was verified unapplied before replacement.
Core baseline preserves pre-existing task tables.
"""
from alembic import op
import sqlalchemy as sa

revision = "5fd05c8a0bef"
down_revision = "0001_core_baseline"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column("google_id", sa.String(255), nullable=False, unique=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("full_name", sa.String(150), nullable=False),
        sa.Column("profile_picture", sa.String(500)),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        schema="public",
    )
    op.add_column("tasks", sa.Column("user_id", sa.BigInteger(), nullable=True), schema="public")
    op.create_index("ix_public_tasks_user_id", "tasks", ["user_id"], schema="public")
    op.create_foreign_key("fk_tasks_user_id_users", "tasks", "users", ["user_id"], ["id"],
                          source_schema="public", referent_schema="public", ondelete="SET NULL")


def downgrade():
    raise RuntimeError("Destructive downgrade disabled; restore an audited backup instead")
