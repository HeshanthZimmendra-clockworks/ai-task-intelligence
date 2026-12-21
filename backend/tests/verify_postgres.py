"""Verify migrations and API against a NEW disposable PostgreSQL database.

Never accepts an existing test database. Requires CREATE DATABASE privilege.
Run from backend: python tests/verify_postgres.py
"""
import os
import subprocess
import sys
from pathlib import Path
from uuid import uuid4
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sqlalchemy import create_engine, text
from psycopg import sql
from app.db.database import DATABASE_URL


def main():
    name = "codex_backend_test_" + uuid4().hex
    admin = create_engine(DATABASE_URL, isolation_level="AUTOCOMMIT", hide_parameters=True,
                          connect_args={"connect_timeout": 10})
    created = False
    try:
        with admin.connect() as connection:
            connection.connection.driver_connection.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(name)))
            created = True
        env = dict(os.environ, DB_NAME=name)
        subprocess.run([sys.executable, "-m", "alembic", "upgrade", "0001_core_baseline"], env=env, check=True)
        test_url = DATABASE_URL.set(database=name)
        test_engine = create_engine(test_url, hide_parameters=True)
        with test_engine.begin() as connection:
            connection.execute(text("INSERT INTO public.tasks (title) VALUES ('Legacy preserved')"))
            connection.execute(text("CREATE INDEX legacy_test_index ON public.tasks(title)"))
            before = dict(connection.execute(text("SELECT * FROM public.tasks")).mappings().one())
        subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"], env=env, check=True)
        subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"], env=env, check=True)
        with test_engine.begin() as connection:
            after = dict(connection.execute(text("SELECT * FROM public.tasks")).mappings().one())
            assert after.pop("user_id") is None
            assert after == before, "Migration modified a legacy record"
            assert connection.execute(text("SELECT to_regclass('public.legacy_test_index') IS NOT NULL")).scalar()
            connection.execute(text("DROP INDEX public.legacy_test_index"))
        test_engine.dispose()
        subprocess.run([sys.executable, "-m", "alembic", "check"], env=env, check=True)
        env["ISOLATED_POSTGRES_URL"] = test_url.render_as_string(hide_password=False)
        subprocess.run([sys.executable, "-m", "pytest", "tests/test_api.py", "-q"], env=env, check=True)
        print("Disposable PostgreSQL migration/API verification passed")
    finally:
        if created:
            # Only drop the exact random database successfully created by this invocation.
            assert name.startswith("codex_backend_test_") and len(name) == 51
            with admin.connect() as connection:
                connection.connection.driver_connection.execute(sql.SQL("DROP DATABASE {} WITH (FORCE)").format(sql.Identifier(name)))
        admin.dispose()


if __name__ == "__main__":
    main()
