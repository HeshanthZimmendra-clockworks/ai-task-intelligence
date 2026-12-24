# AI Task Intelligence

A React/TypeScript frontend integrated with the existing FastAPI API. The project
remains at `D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend`.

## Run locally

```powershell
Set-Location 'D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend'
npm ci
npm run dev
```

Open http://localhost:5173. The backend must run at http://127.0.0.1:8000.
Port 5173 is fixed to match the inspected backend CORS configuration. If this
project's server is already running, open it instead of starting a second copy.

The ignored `.env` has been configured with the API base URL and the backend's
public Google Web client ID. For another environment, copy `.env.example` to `.env`
and configure those two public values. The Google Console must authorize the
exact frontend origin. Restart Vite after changing environment values.

The sign-in button uses Google Identity Services; its credential is verified by
`POST /api/v1/auth/google`, then the application calls `/auth/me`. JWTs stay in
memory, never localStorage/sessionStorage. A non-sensitive returning-user marker
allows a One Tap reauthentication attempt after reload. Browsers may require the
Google sign-in button again. The backend provides no refresh token or cookie
session. Logout and 401/403 clear the session and Query cache.

## Features

- Responsive desktop sidebar and mobile/tablet modal navigation.
- Dashboard with all ten supported metrics, live status/priority charts,
  completion overview, recent tasks/activity, and overdue tasks.
- Task creation, details, editing, progress, confirmed deletion, search, status and
  priority filters, sorting, URL state, and backend pagination.
- Task-scoped blockers: create, resolve, reopen, confirmed deletion.
- Workspace and task activity, with change metadata and limits up to 100.
- Account details, protected routes, expiry handling, and route fallback.
- Reusable controls, accessible labels/dialogs, notifications, skeletons, loading,
  error/retry, and empty states. Reduced motion is respected.

AI classification is available from a task's detail page and the AI insights
page. Select a task, choose Groq (default) or OpenAI (paid), and click **Classify
task**. Requests use the signed-in session and call
`POST /api/v1/ai/tasks/{task_id}/classify?provider_name=groq`. The API must include
the AI router and its database migration. OpenAI requires backend enablement.
Results show suggested category/priority, explanation, clarification questions,
and expandable execution details including the run ID. Suggestions do not update
task records. Model calls are never automatically retried by the frontend.
For local classification development, `.env.development.local` overrides the API
URL to `http://127.0.0.1:8000/api/v1`; production configuration is separate.

There is no time-series productivity endpoint, blocker severity, or
blocker-description editing endpoint; those capabilities are not fabricated.

## Verification

```powershell
npm run check:react
npm run lint
npm run build
npm run test:integration
```

Expected: shared React instances, no lint/TypeScript errors, a generated `dist`
build, and 14 passing integration groups. The integration suite uses the existing
Python environment at `..\..\.venv\Scripts\python.exe`. Override it if necessary:

```powershell
$env:BACKEND_PYTHON = 'C:\path\to\venv\Scripts\python.exe'
npm run test:integration
```

Tests start the real FastAPI routers/services/repositories in a disposable process
on 127.0.0.1:18761 using a temporary SQLite database, independent connections, and
WAL. Google verification is stubbed only in that test process. No PostgreSQL
connection or migration runs. These tests verify frontend API adapters and form
schemas, not a real Google login or production PostgreSQL CRUD.

For browser verification with disposable data, run this in a separate terminal:

```powershell
Set-Location 'D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tests'
& '..\..\..\.venv\Scripts\python.exe' -B isolated_api.py 18762
```

Open http://localhost:5173/tests/ui.html. A visible banner identifies the isolated
workspace. The harness checks the test-server marker before authenticating and
renders the real application. Optional `?path=/tasks` opens a route directly.
Stop the fixture with Ctrl+C; its temporary database is cleaned up. This harness
and the development-only `/ui-preview` component gallery are absent from the
production build and are not authentication options in the application.

## Production

```powershell
npm run build
npm run preview
```

Deploy only `dist`. Configure your host to serve `index.html` for application
routes such as `/tasks/123`. Configure the production API URL and Google client
ID before building, and add the exact production origin to backend CORS and
Google Console. No backend secrets belong in `VITE_*` values.

## Project records

- [API integration contract](docs/API_INTEGRATION.md)
- [Initial inspection and hook diagnosis](docs/PROJECT_INSPECTION.md)
- [Phase record](docs/PROJECT_PROGRESS.md)
- [Implementation report and verification limits](docs/IMPLEMENTATION_REPORT.md)
- [Complete frontend file contents](docs/FRONTEND_FILES.md)
- [Current source-generated OpenAPI](docs/openapi.current.json)
## Production sign-in configuration

The committed `.env.production` contains only public browser configuration: the
Render API URL and the Google Web client ID matching the backend. Vite includes
these in the production build; Vercel environment variables take precedence.
If you define `VITE_GOOGLE_CLIENT_ID` in Vercel, keep it nonempty and equal to
Render's `GOOGLE_CLIENT_ID`, then redeploy after any change.

Authorize `https://ai-task-intelligence-alpha.vercel.app` under Authorized JavaScript
origins in the Google Cloud Web OAuth client. Do not include `/login`. The backend
CORS settings must include that origin. Never add Google client secrets, JWT
signing keys, or database credentials to any `VITE_` variable.

See [production sign-in recovery](docs/PRODUCTION_SIGN_IN.md) for the exact
Vercel/Render settings and verified deployment diagnosis.
