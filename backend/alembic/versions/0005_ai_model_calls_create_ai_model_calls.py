"""Create the AI model-call audit table."""

from alembic import op
import sqlalchemy as sa


revision = "0005_ai_model_calls"
down_revision = "0004_core_indexes"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "ai_model_calls",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("run_id", sa.String(100), nullable=False),
        sa.Column(
            "user_id",
            sa.BigInteger(),
            sa.ForeignKey("public.users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("provider", sa.String(20), nullable=False),
        sa.Column("model", sa.String(150), nullable=False),
        sa.Column("prompt_version", sa.String(100), nullable=False),
        sa.Column("attempt_number", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(20), nullable=False),
        sa.Column(
            "started_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "finished_at",
            sa.DateTime(timezone=True),
            nullable=True,
        ),
        sa.Column("latency_ms", sa.Float(), nullable=True),
        sa.Column("input_tokens", sa.Integer(), nullable=True),
        sa.Column("output_tokens", sa.Integer(), nullable=True),
        sa.Column("error_code", sa.String(100), nullable=True),
        schema="public",
    )

    op.create_index(
        "ix_public_ai_model_calls_run_id",
        "ai_model_calls",
        ["run_id"],
        schema="public",
    )

    op.create_index(
        "ix_public_ai_model_calls_user_id",
        "ai_model_calls",
        ["user_id"],
        schema="public",
    )


def downgrade():
    raise RuntimeError(
        "Destructive downgrade disabled; restore an audited backup instead."
    )