# Phase 1 inspection and dependency diagnosis

Inspected 2026-12-21. Actual Vite root:
`D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend`.
No project move or recreation was performed. The parent frontend directory has
its own package.json, lockfile, and node_modules. These were left intact.
No AGENTS.md was found beneath D:\ai-task-intelligence during inspection.
The repository already contains many staged/unstaged backend changes belonging
to the user; they were not reset, overwritten, committed, or included in our edits.

## Backend architecture

FastAPI main registers five routers under /api/v1. Routes depend on a SQLAlchemy
Session and get_current_user. Authentication validates JWTs and active users;
services enforce task ownership; repositories scope reads to user_id. PostgreSQL
uses public schema and native status/priority enums. Psycopg connections require
configured SSL mode, hide SQL parameters, pre-ping, and have a connection timeout.

The actual service folder is app/service (singular). Services coordinate task
lifecycle changes and activity writes in a shared transaction, with rollback on
failure. Database sessions close in a yield dependency. There is no schema creation
or migration in application startup. Alembic contains a preserving baseline,
nullable ownership migration, and two index migrations. They were read, not run.

Users have Google ID/email uniqueness, profile details, and an active flag. Tasks
have a nullable user owner, enums, progress, deadline/start/completion/create/update
timestamps, and relationships to blockers, activity logs, AI insights. Task child
foreign keys cascade deletes; user deletion sets task ownership null. Legacy
unowned tasks are deliberately excluded from all personal APIs.

Dashboard queries aggregate owned tasks; blocker/activity queries join tasks or
check parent ownership. Error handlers sanitize DB and unexpected exceptions into
an error envelope. Request logging records request IDs/duration without bodies.
CORS wraps responses so errors receive the same allowed-origin policy.

The complete endpoint/body/query/response/error mapping is in API_INTEGRATION.md.
AI insight storage is present, but AI functionality is not exposed through the API.

## Frontend before changes

- React/React DOM 19.3.1 locally, Vite 8.4.5, TypeScript 6.0.3, plugin-react 6.3.1.
- App.tsx correctly renders BrowserRouter with a layout and one root route.
  main.tsx uses React DOM createRoot and StrictMode correctly.
- Existing layout/dashboard are a static scaffold. Task/blocker/activity links
  have no route implementations; search/settings/logout/create controls are not
  wired; displayed zero metrics do not come from the backend. No authentication,
  API integration, forms, notifications, or real charts existed.
- No .env existed in the actual Vite directory. A safe .env.example was added.
- tsconfig lacked an explicit strict flag; strict mode is now enabled in app/node.
- index.css already imports tailwindcss. Vite was missing the Tailwind plugin.
- eslint.config.js contained Vite configuration instead of ESLint configuration.
- Original build failed TS7031 for Sidebar's isActive callback; lint could not
  load the invalid configuration.

## Proven invalid hook call root cause

Originally, npm ls from the actual Vite root showed only React/React DOM.
Router and Lucide were not declared/installed in that root. Node resolved both
from the parent frontend/node_modules; their React import also resolved there.
The app renderer resolved React from frontend/frontend/node_modules.

Both installations reported version 19.3.1, but comparing the required module
objects returned **false**. Hook dispatchers belong to those module objects, so
matching version strings alone do not prevent this failure. This explains the
BrowserRouter useRef error. The entry point and hook usage were not the cause.

Fix: install every required dependency in the actual Vite root and update its
lockfile; use Vite resolve.dedupe for react/react-dom as an additional guard.
BrowserRouter remains in place. No alias, router replacement, forced peer install,
React downgrade, parent-folder deletion, or removal of StrictMode was needed.

After repair, direct module-identity comparisons return **true** for React DOM,
Router, Lucide, Query, React Hook Form, and Recharts. npm ls shows a single deduped
React 19.3.1 tree for the actual application. A separate unused parent installation
still exists on disk; it is not part of the repaired application's dependency tree.

## Installed compatibility analysis

| Package | Installed | Relevant compatibility |
| --- | --- | --- |
| react / react-dom | 19.3.1 / 19.3.1 | Matching renderer and shared module instance |
| react-router-dom | 7.18.8 | React/DOM >=18 |
| @tanstack/react-query | 5.108.9 | React 18 or 19 |
| lucide-react | 1.94.0 | Includes React 19 |
| recharts | 3.11.3 | Includes React/DOM 19 |
| react-hook-form | 7.94.0 | Includes React 19 |
| zod | 4.6.7 | Supported by installed resolver |
| @hookform/resolvers | 7.0.24 | RHF ^7.55.0 and Zod ^3.25 or ^4 |
| axios | 1.22.0 | No React peer dependency |
| tailwindcss / @tailwindcss/vite | 4.3.5 / 4.3.5 | Vite plugin supports Vite 8 |
| vite | 8.4.5 | Node ^20.19 or >=22.12; installed Node 26.13.1 satisfies |
| typescript / typescript-eslint | 6.0.3 / 8.77.0 | Strict compile and lint executed successfully |
| eslint | 10.17.0 | Repaired flat config loads and lints successfully |

Versions/peer ranges were read from installed package metadata; npm install
completed without force/legacy-peer-deps and synchronized the local lockfile.
No blanket upgrades to the existing React/Vite toolchain were made.

## Foundation changes

- vite.config.ts: React and Tailwind plugins, React dedupe, fixed localhost:5173
  with strictPort so development cannot silently drift outside backend CORS.
- eslint.config.js: TypeScript flat configuration with Hooks and refresh rules.
- tsconfig.app.json and tsconfig.node.json: explicit strict mode.
- package.json/package-lock.json: requested libraries declared in the real root.
- src/lib/query-client.ts and src/main.tsx: QueryClientProvider, 30-second stale
  time, limited read retries, no automatic mutation retries.
- src/api/axios.ts: central API base/timeout. Authentication interceptors are
  intentionally pending the authentication phase; this is not an integrated API.
- .env.example/.gitignore: public configuration template and ignored real env files.

Complete replacement contents and file-specific checks are in FOUNDATION_FILES.md.

## Verification evidence and limits

- npm run build: passed TypeScript build and Vite production bundle.
- npm run lint: passed (exit 0).
- npm ls and direct module identities: passed; no duplicate React in app tree.
- Browser opened existing localhost:5173 Vite server: root route rendered with
  BrowserRouter, one root child, no captured console errors/warnings. Tailwind
  computed sidebar display=flex, width=256px; background uses generated oklch color.
- A second dev server on 5173 was correctly refused because the user's existing
  server already owns that port. It was not killed. Verification used that server.
- Backend settings loaded and runtime OpenAPI generated without a DB connection.
  Configured CORS origins are localhost:5173 and localhost:3000; client ID exists;
  no secrets were printed or copied to frontend code.
- Initial sandboxed backend /health probe timed out. Repeating authorized
  read-only requests outside the network sandbox succeeded: /health HTTP 200;
  /health/ready HTTP 200 (database SELECT 1 succeeded); /auth/me and
  /dashboard/summary without credentials HTTP 401 with the documented error
  envelope; CORS preflight HTTP 200 allowing http://localhost:5173. Vite root
  also returned HTTP 200. No authenticated user data was fetched or mutated.
- Existing model relationship unittest: 1 passed. It configures mappers only;
  it does not connect to PostgreSQL.
- Existing API tests could not start: pytest is not installed. The dashboard
  unittest also cannot import TestClient because installed Starlette requires
  httpx2. requirements-dev.txt currently lists httpx, not httpx2; the backend
  development environment/dependency declaration needs reconciliation before
  claiming those tests run. No backend packages were changed during this phase.
- Current source-generated OpenAPI has 15 paths/20 operations. Checked-in backend
  openapi.json has matching schemas/paths but differing path definitions. Export
  in docs/openapi.current.json represents the current source. The running backend
  /openapi.json was fetched read-only and exactly matches that source export.
- No live Google login, authenticated API CRUD, responsive layout, or
  non-root route functionality is claimed. These remain phase acceptance checks.

Reference guidance consulted: React's invalid hook call documentation
(https://react.dev/warnings/invalid-hook-call-warning), Tailwind's Vite setup
(https://tailwindcss.com/docs/installation/using-vite), and ESLint flat config
(https://eslint.org/docs/latest/use/configure/configuration-files).
