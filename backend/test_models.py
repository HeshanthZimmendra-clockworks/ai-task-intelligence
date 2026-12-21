from app.db.database import engine
from app.db.base import Base

expected_tables = {
    "public.tasks",
    "public.task_blockers",
    "public.task_activity_logs",
    "public.task_ai_insights"
}

print("\nSQLAlchemy registered tables:")

for table_name in Base.metadata.tables:
    print(table_name)


print("\nChecking PostgreSQL tables...")

with engine.connect() as connection:

    from sqlalchemy import inspect

    inspector = inspect(connection)

    existing_tables = {
        f"public.{table}"
        for table in inspector.get_table_names(schema="public")
    }


missing_tables = expected_tables - existing_tables

if not missing_tables:

    print("\nAll four PostgreSQL tables exist!")

else:

    print("\nMissing tables:")

    for table in missing_tables:
        print(table)