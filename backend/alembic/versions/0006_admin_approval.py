"""Database-backed administrators and one-time user approval (including existing users)."""
from alembic import op
import sqlalchemy as sa

revision = "0006_admin_approval"
down_revision = "0005_ai_model_calls"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "admins",
        sa.Column("id", sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("token_version", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("failed_attempts", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("locked_until", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        schema="public",
    )
    # Constant default deliberately gates every existing user as well as new accounts.
    op.add_column("users", sa.Column("approval_status", sa.String(20), nullable=False, server_default="pending"), schema="public")
    op.add_column("users", sa.Column("reviewed_at", sa.DateTime(timezone=True)), schema="public")
    op.add_column("users", sa.Column("reviewed_by", sa.BigInteger(), sa.ForeignKey("public.admins.id")), schema="public")
    op.create_check_constraint("ck_users_approval_status", "users", "approval_status IN ('pending', 'approved', 'rejected')", schema="public")
    op.create_index("ix_public_users_approval_status", "users", ["approval_status"], schema="public")


def downgrade():
    raise RuntimeError("Destructive downgrade disabled; restore an audited backup instead.")
