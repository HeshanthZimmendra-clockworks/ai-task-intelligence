# AI Task Intelligence backend

FastAPI, PostgreSQL, SQLAlchemy, Google ID token authentication and JWT access tokens.
The core backend includes owned task CRUD/search, lifecycle tracking, blockers,
transactional activity history and dashboard analytics. Future AI integrations can
be added behind services without changing task ownership or API contracts.

Start from `backend/`:

```powershell
python -m pip install -r requirements.txt
# Configure .env from .env.example first.
python -m alembic upgrade head
python -m uvicorn app.main:app --reload
```

Read [deployment and migration safety](DEPLOYMENT.md) before applying migrations to
an existing database. No migration drops or resets existing data. Legacy unowned
tasks stay private until an administrator reviews their provenance.

- [React integration guide and API examples](REACT_INTEGRATION.md)
- [Deployment, environment configuration and Docker](DEPLOYMENT.md)
- [Dashboard analytics semantics](DASHBOARD.md)
- [Implementation and verification checklist](BACKEND_STATUS.md)
- [OpenAPI contract](openapi.json); interactive docs: `/docs`

Run `python -m pip install -r requirements-dev.txt` then `python -m pytest -q`.
Default tests use an in-memory database. PostgreSQL verification uses a uniquely
named disposable database; never run destructive tests on existing databases.
