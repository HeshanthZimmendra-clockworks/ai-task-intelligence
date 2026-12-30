import os
# Configure test credentials before importing application modules. No real DB access.
os.environ.update(DB_HOST="localhost", DB_NAME="isolated_test", DB_USER="test",
    DB_PASSWORD="test", GOOGLE_CLIENT_ID="test-client", ENVIRONMENT="test",
    JWT_SECRET_KEY="isolated-test-secret-of-at-least-32-characters")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event, text
from sqlalchemy.ext.compiler import compiles
from sqlalchemy import BigInteger
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from app.db.base import Base
from app.db.database import get_db
from app.main import app
from app.models import User
from app.core.security import create_access_token


@compiles(BigInteger, "sqlite")
def sqlite_bigint(type_, compiler, **kw):
    return "INTEGER"


@pytest.fixture
def api():
    isolated_url = os.environ.get("ISOLATED_POSTGRES_URL")
    if isolated_url:
        from sqlalchemy.engine import make_url
        target = make_url(isolated_url)
        if not (target.database or "").startswith("codex_backend_test_"):
            raise RuntimeError("Refusing tests against a non-disposable PostgreSQL database")
        engine = create_engine(target, hide_parameters=True)
    else:
        engine = create_engine("sqlite://", poolclass=StaticPool,
        connect_args={"check_same_thread": False},
        execution_options={"schema_translate_map": {"public": None}})
    if not isolated_url:
        @event.listens_for(engine, "connect")
        def enable_fks(connection, record):
            connection.execute("PRAGMA foreign_keys=ON")
        Base.metadata.create_all(engine)
    else:
        with engine.begin() as connection:
            connection.execute(text("TRUNCATE public.admins, public.users, public.tasks, public.task_blockers, public.task_activity_logs, public.task_ai_insights RESTART IDENTITY CASCADE"))
    db = Session(engine)
    db.add_all([User(id=i, google_id=str(i), email=f"{i}@example.com", full_name=f"User {i}", approval_status="approved") for i in (1, 2)])
    db.commit()
    if isolated_url:
        db.execute(text("SELECT setval(pg_get_serial_sequence('public.users', 'id'), 2)"))
        db.commit()
    def override():
        try:
            yield db
        except Exception:
            db.rollback()
            raise
    app.dependency_overrides[get_db] = override
    with TestClient(app, raise_server_exceptions=False) as client:
        headers = {"Authorization": f"Bearer {create_access_token(1)}"}
        yield client, db, headers
    app.dependency_overrides.clear()
    db.close()
    engine.dispose()
