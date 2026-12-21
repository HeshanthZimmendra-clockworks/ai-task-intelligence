from logging.config import fileConfig

from alembic import context

from app.db.base import Base
from app.db.database import engine
import app.models


config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# SQLAlchemy metadata containing all registered application models.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations without creating a database connection."""

    context.configure(
        url=engine.url.render_as_string(hide_password=False),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_schemas=True,
        compare_type=True,
        version_table_schema="public"
    )

    with context.begin_transaction():
        context.run_migrations()


def include_name(name, type_, parent_names):
    if type_ == "schema":
        return name == "public"
    if type_ == "table":
        return name != "alembic_version"
    return True


def run_migrations_online() -> None:
    # Reflect public explicitly, rather than mixing public and default-schema
    # identities. This prevents spurious FK replacement and version-table drops.
    from sqlalchemy import text
    with engine.begin() as connection:
        previous_default = connection.dialect.default_schema_name
        connection.execute(text("SET LOCAL search_path TO pg_catalog"))
        connection.dialect.default_schema_name = "pg_catalog"
        try:
            context.configure(
                connection=connection,
                target_metadata=target_metadata,
                include_schemas=True,
                include_name=include_name,
                compare_type=True,
                version_table_schema="public",
            )
            with context.begin_transaction():
                context.run_migrations()
        finally:
            connection.dialect.default_schema_name = previous_default


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()