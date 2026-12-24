# Deployment and database safety

Run commands from `backend/` with Python 3.12.

```powershell
python -m pip install -r requirements.txt
python -m alembic current
python -m alembic history
```

## Migration audit

The configured existing PostgreSQL database was inspected read-only during this
implementation. Alembic reported no current revision; `public.users` and
`public.tasks.user_id` did not exist. Three legacy tasks existed. The unsafe,
unapplied generated ownership revision was therefore replaced before application.
No applied revision was edited. The new chain is:

1. `0001_core_baseline`: create missing core task tables and enum types on a new
   database, preserving all pre-existing core tables.
2. `5fd05c8a0bef`: add users, nullable ownership, a named foreign key, and its index.
3. `0003_query_indexes`: add owner/date/status/priority and child query indexes.
4. `0004_core_indexes`: ensure fresh databases have the same core indexes as legacy databases.

The chain does not drop tables, indexes, constraints, enum values, or records.
Legacy `user_id` values remain NULL. Downgrades are intentionally disabled.
Existing child foreign keys and indexes remain intact. Alembic reflection explicitly
uses the public schema and excludes its version table to prevent accidental
version-table drops and spurious foreign-key replacements. On large tables, schedule
index creation for a maintenance window because ordinary index creation can block
writes. A pre-existing incompatible schema must be reviewed before migration.

Before each production migration, take a provider snapshot or `pg_dump` backup,
verify the target database and current revision, then run:

```powershell
python -m alembic upgrade head
python -m alembic current
```

Migrations do not run automatically when the web server starts. Run them once as
a release step, before starting new workers. Never use `stamp head` to conceal a
failed migration. Never downgrade or delete `alembic_version` to recover.

## Legacy task adoption

Unowned tasks are inaccessible through every private API; there is no public
claim endpoint. Keep them unowned until an administrator verifies provenance and
the correct Google account in `public.users`. Back up the database, then update
only an explicitly reviewed list of task IDs in a transaction, with
`WHERE user_id IS NULL`. Compare the affected count with the reviewed list,
record an adoption activity for every task, and commit only if every ID matches.
Do not assign all legacy tasks to the first person who signs in. Child records
inherit visibility from their parent task without rewriting child rows.

## Configuration

Copy `.env.example` to `.env` for local development; set real secrets privately.
Generate a JWT secret with `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
The JWT algorithm is restricted to HS256. Tokens expire after 60 minutes by default.
Changing the secret invalidates every outstanding token. Never commit `.env`.
Configure the Google Web OAuth client with your React application's actual origins;
the backend accepts Google ID credentials, not Google access tokens. Use the same
client ID in React and `GOOGLE_CLIENT_ID` on the backend.

`CORS_ORIGINS` is a JSON array of explicit React origins. Set `ENVIRONMENT=production`
and `DEBUG=false` in production. Use HTTPS and `DB_SSLMODE=require` (or the
provider's certificate verification configuration). Use a database role limited
to application operations for runtime; migrations need DDL privileges.

## Render

- Root directory: `backend`
- Build: `pip install -r requirements.txt`
- Pre-deploy/release step: `python -m alembic upgrade head`
- Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT --no-access-log`
- Health check: `/health/ready`
- Set all `.env.example` variables in Render's environment settings; do not upload `.env`.
- Select Python 3.12 in the service configuration.

`/health` is process liveness; `/health/ready` checks database connectivity and
returns 503 on connection failure. API logs contain generated request IDs,
method, status and elapsed time, never authorization tokens, request bodies, SQL
parameters, database passwords or Google credentials. Disable Uvicorn access logs
to keep arbitrary URL query strings out of production logs.

## Docker

```powershell
docker build -t ai-task-intelligence-backend .
docker compose run --rm api python -m alembic upgrade head
docker compose up -d
```

The container runs as an unprivileged user. Compose uses the existing external
PostgreSQL connection configured in `.env`; it does not reset or provision your
database. If using PostgreSQL on the Windows host, configure `host.docker.internal`.
The Docker daemon must be running to build or start containers.

## Tests

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m compileall -q app alembic tests
```

Default tests use in-memory SQLite, never the configured development database.
`python tests/verify_postgres.py` requires CREATE DATABASE permission: it creates a
uniquely named disposable database, applies migrations, tests the APIs, and drops
only that database in a finally block. Never set `ISOLATED_POSTGRES_URL` manually
to a development or production database. Tests must not be pointed at real data.
Google network verification is mocked in automated tests; finish a real browser
Google sign-in through the React client before approving a production launch.
No Groq, LangChain, LangGraph or Neo4j code is required for core operations; future
integrations can use the existing insight model behind separate services.
