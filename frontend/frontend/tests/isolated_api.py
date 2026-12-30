"""Run the real backend with temporary SQLite and stub Google ONLY in this test process.

No PostgreSQL connection, production credentials, migrations, or source changes.
This is never imported by the frontend application or the user's backend server.
"""
import os
import sys
import atexit
import tempfile
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)

os.environ.update(
    DB_HOST="isolated.invalid", DB_NAME="isolated_frontend_test", DB_USER="test",
    DB_PASSWORD="test", GOOGLE_CLIENT_ID="isolated-google-client",
    JWT_SECRET_KEY="frontend-integration-test-secret-at-least-32-characters",
    ENVIRONMENT="test", LOG_LEVEL="ERROR", JWT_ACCESS_TOKEN_EXPIRE_MINUTES="60",
    CORS_ORIGINS='["http://localhost:5173"]',
)
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "backend"))

from sqlalchemy import BigInteger, create_engine, event
from sqlalchemy.ext.compiler import compiles
from sqlalchemy.orm import Session
from app.db.base import Base
from app.db.database import get_db
from app.main import app
import importlib


@compiles(BigInteger, "sqlite")
def sqlite_bigint(type_, compiler, **kwargs):
    return "INTEGER"


temporary = tempfile.TemporaryDirectory(prefix="task-intelligence-test-")
engine = create_engine("sqlite:///" + str(Path(temporary.name) / "isolated.sqlite"),
    connect_args={"check_same_thread": False},
    execution_options={"schema_translate_map": {"public": None}})


@event.listens_for(engine, "connect")
def foreign_keys(connection, record):
    connection.execute("PRAGMA foreign_keys=ON")
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA busy_timeout=10000")


Base.metadata.create_all(engine)

# Existing CRUD fixtures deliberately represent users already approved by an admin.
from app.models import Admin, User
from app.core.admin_security import hash_password
with Session(engine) as db:
    db.add(Admin(email="admin@example.invalid", password_hash=hash_password("isolated-admin-password")))
    db.add_all([User(google_id=credential, email=f"{credential}@example.invalid", full_name="Integration Tester", approval_status="approved")
                for credential in ("isolated-user-one", "isolated-user-two")])
    db.commit()


def cleanup():
    engine.dispose()
    temporary.cleanup()


atexit.register(cleanup)


def isolated_db():
    with Session(engine) as db:
        try:
            yield db
        except Exception:
            db.rollback()
            raise


def isolated_google(credential):
    if credential not in ("isolated-user-one", "isolated-user-two", "isolated-pending", "isolated-rejected"):
        raise ValueError("Invalid isolated test credential")
    return {"sub": credential, "email": f"{credential}@example.invalid", "name": "Integration Tester"}


app.dependency_overrides[get_db] = isolated_db
importlib.import_module("app.service.auth_service").verify_google_token = isolated_google


@app.get("/__isolated_test_marker", include_in_schema=False)
def marker():
    return {"isolated": True, "storage": "sqlite-temporary"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=int(sys.argv[1]), log_level="error", access_log=False)
