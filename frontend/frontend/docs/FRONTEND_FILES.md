# Complete current frontend files

All changes below are already applied. Every heading gives an exact absolute path and every fenced block contains the complete current file. See IMPLEMENTATION_REPORT.md for file responsibilities, commands, expected output, and verification limits.

Run npm run check:react, npm run lint, npm run build, and npm run test:integration from the actual frontend root. Expected: all exit 0; 14 integration groups pass.

The complete npm-generated [package-lock.json](../package-lock.json) remains in the project root. Real environment files are omitted; .env.example documents public configuration. The ignored .env contains only the API URL and public Google Web client ID.

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\package.json

````
{
  "name": "frontend",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "lint": "eslint .",
    "check:react": "node scripts/verify-react.mjs",
    "test:integration": "node tests/integration.mjs",
    "preview": "vite preview"
  },
  "dependencies": {
    "@hookform/resolvers": "7.0.24",
    "@tailwindcss/vite": "4.3.5",
    "@tanstack/react-query": "5.108.9",
    "axios": "1.22.0",
    "lucide-react": "1.94.0",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-hook-form": "7.94.0",
    "react-router-dom": "7.18.8",
    "recharts": "3.11.3",
    "tailwindcss": "4.3.5",
    "zod": "4.6.7"
  },
  "devDependencies": {
    "@eslint/js": "^10.0.1",
    "@types/node": "^26.6.12",
    "@types/react": "^19.3.4",
    "@types/react-dom": "^19.3.0",
    "@vitejs/devtools": "^0.9.2",
    "@vitejs/devtools-rolldown": "^0.9.2",
    "@vitejs/devtools-vite": "^0.9.2",
    "@vitejs/plugin-react": "^6.3.1",
    "eslint": "^10.17.0",
    "eslint-plugin-react-hooks": "^7.1.1",
    "eslint-plugin-react-refresh": "^0.5.8",
    "globals": "^17.15.0",
    "typescript": "~6.0.3",
    "typescript-eslint": "^8.76.0",
    "vite": "^8.4.5"
  }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\vite.config.ts

````
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  devtools: false,
  plugins: [react(), tailwindcss()],
  resolve: { dedupe: ['react', 'react-dom'] },
  server: { host: 'localhost', port: 5173, strictPort: true },
})

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\eslint.config.js

````
import js from '@eslint/js'
import { defineConfig, globalIgnores } from 'eslint/config'
import globals from 'globals'
import tseslint from 'typescript-eslint'
import reactHooks from 'eslint-plugin-react-hooks'
import reactRefresh from 'eslint-plugin-react-refresh'

export default defineConfig([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [js.configs.recommended, tseslint.configs.recommended],
    languageOptions: { ecmaVersion: 'latest', globals: globals.browser },
    plugins: { 'react-hooks': reactHooks, 'react-refresh': reactRefresh },
    rules: {
      ...reactHooks.configs.recommended.rules,
      'react-refresh/only-export-components': ['warn', { allowConstantExport: true }],
    },
  },
])

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tsconfig.json

````
{
  "files": [],
  "references": [
    { "path": "./tsconfig.app.json" },
    { "path": "./tsconfig.node.json" }
  ]
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tsconfig.app.json

````
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
    "target": "es2023",
    "lib": ["ES2023", "DOM"],
    "module": "esnext",
    "types": ["vite/client"],
    "allowArbitraryExtensions": true,
    "skipLibCheck": true,
    "strict": true,

    /* Bundler mode */
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",

    /* Linting */
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "erasableSyntaxOnly": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tsconfig.node.json

````
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
    "target": "es2023",
    "lib": ["ES2023"],
    "types": ["node"],
    "skipLibCheck": true,
    "strict": true,

    /* Bundler mode */
    "module": "nodenext",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,

    /* Linting */
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "erasableSyntaxOnly": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["vite.config.ts"]
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\.gitignore

````
# Logs
logs
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*
lerna-debug.log*

node_modules
dist
dist-ssr
*.local
.env
.env.*
!.env.example
test-results
playwright-report

# Editor directories and files
.vscode/*
!.vscode/extensions.json
.idea
.DS_Store
*.suo
*.ntvs*
*.njsproj
*.sln
*.sw?

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\.env.example

````
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
# Public Google Web client ID only; must match backend GOOGLE_CLIENT_ID.
VITE_GOOGLE_CLIENT_ID=

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\index.html

````
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/task-intelligence.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="theme-color" content="#4f46e5" />
    <meta name="description" content="A personal workspace for tasks, progress, blockers, and productivity insights." />
    <title>Task Intelligence</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\public\task-intelligence.svg

````
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="11" fill="#4f46e5"/><path d="m11 21 6 6 13-14" fill="none" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\README.md

````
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

AI insights clearly show unavailable: the backend has storage but no generation
or retrieval API. There is no time-series productivity endpoint, blocker severity,
or blocker-description editing endpoint; those capabilities are not fabricated.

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
````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\App.tsx

````
import { lazy, Suspense, useEffect } from 'react'
import { BrowserRouter, Routes, Route, useLocation } from 'react-router-dom'
import { AuthProvider } from './features/auth/AuthProvider'
import ProtectedLayout from './features/auth/ProtectedLayout'
import LoginPage from './features/auth/LoginPage'
import { ToastProvider } from './components/ui/ToastProvider'
import { PageSkeleton } from './components/ui/States'
import { ErrorBoundary } from './components/common/ErrorBoundary'
import DashboardLayout from './components/layout/DashboardLayout'

const DashboardPage = lazy(() => import('./features/dashboard/DashboardPage'))
const TasksPage = lazy(() => import('./features/tasks/TasksPage'))
const TaskDetailPage = lazy(() => import('./features/tasks/TaskDetailPage'))
const BlockersPage = lazy(() => import('./features/blockers/BlockersPage'))
const ActivitiesPage = lazy(() => import('./features/activities/ActivitiesPage'))
const InsightsPage = lazy(() => import('./features/ai-insights/InsightsPage'))
const OverduePage = lazy(() => import('./features/dashboard/OverduePage'))
const AccountPage = lazy(() => import('./features/auth/AccountPage'))
const NotFoundPage = lazy(() => import('./pages/NotFoundPage'))
const UiPreviewPage = import.meta.env.DEV ? lazy(() => import('./pages/UiPreviewPage')) : null

function DocumentTitle() {
  const { pathname } = useLocation()
  useEffect(() => {
    const label = pathname.startsWith('/login') ? 'Sign in' : pathname.startsWith('/tasks/') ? 'Task details' : pathname.startsWith('/tasks') ? 'My tasks' : pathname.startsWith('/blockers') ? 'Blockers' : pathname.startsWith('/activities') ? 'Activity' : pathname.startsWith('/insights') ? 'AI insights' : pathname.startsWith('/account') ? 'Account' : pathname.startsWith('/overdue') ? 'Overdue tasks' : 'Overview'
    document.title = `${label} · Task Intelligence`
  }, [pathname])
  return null
}

export default function App() {
  return <ErrorBoundary><ToastProvider><AuthProvider><BrowserRouter><DocumentTitle /><Suspense fallback={<div className="p-6"><PageSkeleton /></div>}><Routes>
    <Route path="/login" element={<LoginPage />} />
    <Route element={<ProtectedLayout />}>
      <Route index element={<DashboardPage />} /><Route path="tasks" element={<TasksPage />} /><Route path="tasks/:taskId" element={<TaskDetailPage />} />
      <Route path="blockers" element={<BlockersPage />} /><Route path="activities" element={<ActivitiesPage />} /><Route path="insights" element={<InsightsPage />} />
      <Route path="overdue" element={<OverduePage />} /><Route path="account" element={<AccountPage />} /><Route path="*" element={<NotFoundPage />} />
    </Route>
    {UiPreviewPage && <Route element={<DashboardLayout />}><Route path="ui-preview" element={<UiPreviewPage />} /></Route>}
  </Routes></Suspense></BrowserRouter></AuthProvider></ToastProvider></ErrorBoundary>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\index.css

````
@import "tailwindcss" source("./");

:root {
  font-family: Inter, ui-sans-serif, system-ui, sans-serif;
  color: #18181b;
  background: #f8fafc;

  font-synthesis: none;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-width: 320px;
  min-height: 100vh;
}

button,
input,
textarea,
select {
  font: inherit;
}

button {
  cursor: pointer;
}

@layer base {
  :root { color: #1e293b; background: #f7f8fc; }
  :focus-visible { outline: 3px solid #818cf8; outline-offset: 3px; }
  button:disabled { cursor: not-allowed; }
  a, button, input, textarea, select { -webkit-tap-highlight-color: transparent; }
  h1 { font-size: clamp(1.5rem, 3vw, 1.875rem); font-weight: 700; line-height: 1.25; letter-spacing: -.035em; color: #0f172a; }
}

@layer components {
  .app-shell { @apply min-h-dvh bg-[#f7f8fc]; }
  .desktop-sidebar { @apply fixed inset-y-0 left-0 z-20 hidden w-64 flex-col border-r border-slate-200/80 bg-white lg:flex; }
  .app-body { @apply flex min-h-dvh min-w-0 flex-col lg:pl-64; }
  .app-header { @apply sticky top-0 z-10 flex h-[76px] shrink-0 items-center justify-between gap-3 border-b border-slate-200/80 bg-white/95 px-4 backdrop-blur-sm sm:px-7 lg:px-9; }
  .main-content { @apply min-w-0 flex-1 p-4 outline-none sm:p-7 lg:p-9; }
  .app-footer { @apply flex flex-wrap justify-between gap-2 px-4 py-5 text-[11px] text-slate-400 sm:px-7 lg:px-9; }
  .brand-icon { @apply flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-indigo-600 text-white shadow-sm; }
  .nav-link { @apply flex min-h-11 items-center gap-3 rounded-lg px-3 py-3 text-sm font-medium text-slate-500 transition-colors hover:bg-slate-50 hover:text-slate-900; }
  .nav-link-active { @apply bg-indigo-50 text-indigo-700 hover:bg-indigo-50 hover:text-indigo-700; }
  .account-link { @apply flex min-h-11 items-center gap-3 rounded-lg px-1; }
  .avatar { @apply flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-indigo-100 bg-indigo-50 text-sm font-semibold text-indigo-700; }
  .eyebrow { @apply text-[10px] font-semibold uppercase tracking-[.16em] text-slate-400; }
  .page-heading { @apply mb-7 flex flex-wrap items-center justify-between gap-4; }
  .page-heading > div:first-child { min-width: 0; flex: 1 1 240px; overflow-wrap: anywhere; }
  .page-heading .eyebrow { @apply mb-2 text-indigo-500; }
  .card { @apply min-w-0 rounded-xl border border-slate-200/80 bg-white p-5 shadow-[0_2px_4px_0_#0f172a03] sm:p-6; }
  .section-title { @apply text-sm font-semibold text-slate-900; }
  .btn { @apply inline-flex min-h-11 items-center justify-center gap-2 rounded-lg border px-4 py-2.5 text-sm font-medium transition-colors disabled:opacity-50; }
  .btn-primary { @apply border-indigo-600 bg-indigo-600 text-white shadow-sm hover:border-indigo-700 hover:bg-indigo-700; }
  .btn-secondary { @apply border-slate-200 bg-white text-slate-700 shadow-sm hover:bg-slate-50; }
  .btn-danger { @apply border-red-600 bg-red-600 text-white hover:bg-red-700; }
  .btn-ghost { @apply border-transparent bg-transparent text-slate-500 hover:bg-slate-100 hover:text-slate-800; }
  .icon-button { @apply h-11 w-11 p-2; }
  .field { @apply flex min-w-0 flex-col gap-2; }
  .field > label { @apply text-sm font-medium text-slate-700; }
  .input { @apply block min-h-11 w-full min-w-0 rounded-lg border border-slate-200 bg-white px-3 py-2.5 text-sm text-slate-800 shadow-sm placeholder:text-slate-400 disabled:bg-slate-50 disabled:text-slate-500; }
  .input[aria-invalid=true] { @apply border-red-400; }
  textarea.input { @apply resize-y; }
  .empty-state { @apply flex flex-col items-center px-2 py-10 text-center; }
  .empty-icon { @apply mb-4 flex h-12 w-12 items-center justify-center rounded-2xl border border-slate-100 bg-slate-50 text-slate-400; }
  .empty-state h3 { @apply text-sm font-semibold text-slate-800; }
  .empty-state > p { @apply mt-2 max-w-sm text-sm leading-6 text-slate-500; }
  .error-state { @apply flex items-start gap-3 rounded-lg border border-red-200 bg-red-50 p-4 text-red-800; }
  .error-state h3 { @apply text-sm font-semibold; }
  .skeleton { @apply w-full animate-pulse rounded-lg bg-slate-100; }
  .pagination { @apply flex flex-wrap items-center justify-between gap-4; }
  .dialog { @apply fixed m-auto max-h-[calc(100dvh-2rem)] w-[calc(100%-2rem)] max-w-xl overflow-y-auto rounded-2xl border border-slate-200 bg-white p-0 shadow-2xl; }
  .dialog::backdrop { background: rgb(15 23 42 / .4); backdrop-filter: blur(2px); }
  .dialog-inner { @apply p-5 sm:p-7; }
  .dialog-drawer { @apply inset-y-0 left-0 right-auto m-0 h-dvh max-h-dvh w-[min(320px,90vw)] max-w-none rounded-none border-0; }
  .toast-region { @apply pointer-events-none fixed bottom-4 right-4 z-50 flex w-[calc(100%-2rem)] max-w-sm flex-col gap-3; }
  .toast { @apply pointer-events-auto flex items-start gap-3 rounded-xl border border-slate-200 bg-white p-4 text-slate-800 shadow-lg; }
  .skip-link { @apply fixed -top-20 left-4 z-50 rounded-lg bg-indigo-600 px-5 py-3 text-white focus:top-3; }
  .badge { @apply inline-flex items-center gap-1.5 whitespace-nowrap rounded-md px-2 py-1 text-[11px] font-medium; }
  .data-table { @apply w-full border-collapse text-left text-sm; }
  .data-table th { @apply border-b border-slate-100 bg-slate-50/70 px-4 py-3 text-[11px] font-medium uppercase tracking-wider text-slate-500; }
  .data-table td { @apply border-b border-slate-100 px-4 py-4 align-middle; }
  .data-table tr:last-child td { @apply border-b-0; }
  .table-scroll { @apply -mx-5 overflow-x-auto sm:-mx-6; }
  .metric-value { @apply mt-3 text-3xl font-semibold tracking-tight text-slate-900 tabular-nums; }
  .info-banner { @apply flex items-start gap-3 rounded-xl border border-indigo-100 bg-indigo-50/60 p-4 text-sm leading-6 text-indigo-900; }
  .login-page { @apply grid min-h-dvh bg-white lg:grid-cols-2; }
  .login-story { @apply hidden flex-col border-r border-slate-200/70 bg-[#f4f5fb] p-10 lg:flex xl:p-16; }
  .login-panel { @apply flex min-w-0 items-center justify-center px-6 py-12 sm:px-10; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; scroll-behavior: auto !important; transition-duration: .01ms !important; }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\main.tsx

````
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./index.css";
import App from "./App.tsx";
import { QueryClientProvider } from "@tanstack/react-query";
import { queryClient } from "./lib/query-client";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <App />
    </QueryClientProvider>
  </StrictMode>,
);

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\activities.api.ts

````
import { z } from 'zod'
import { api } from './axios'
import { decode } from './decode'
import { activitySchema } from '../types/api'

export const activitiesApi = {
  recent: (limit = 20, signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/activities', { params: { limit }, signal }), z.array(activitySchema)),
  task: (taskId: number, limit = 20, signal?: AbortSignal) => decode(api.get<unknown>(`/tasks/${taskId}/activities`, { params: { limit }, signal }), z.array(activitySchema)),
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\auth.api.ts

````
import { api } from './axios'
import { decode } from './decode'
import { tokenSchema, userSchema } from '../types/api'

export const authApi = {
  login: (credential: string) => decode(api.post<unknown>('/auth/google', { credential }), tokenSchema),
  me: (signal?: AbortSignal) => decode(api.get<unknown>('/auth/me', { signal }), userSchema),
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\axios.ts

````
import axios from 'axios'
import { session } from '../features/auth/session'

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api/v1',
  timeout: 15_000,
  headers: { Accept: 'application/json' },
})

api.interceptors.request.use(config => {
  // A Google ID credential exchange must never carry an old access token.
  const token = session.getToken()
  if (token && config.url !== '/auth/google') config.headers.set('Authorization', `Bearer ${token}`)
  return config
})
api.interceptors.response.use(response => response, (error: unknown) => {
  if (axios.isAxiosError(error) && error.config?.headers.has('Authorization') && [401, 403].includes(error.response?.status ?? 0)) {
    // Ignore failures belonging to an already replaced session.
    if (error.config.headers.get('Authorization') === `Bearer ${session.getToken()}`) {
      session.clear(error.response?.status === 403 ? 'Your account is inactive. Please contact your administrator.' : 'Your session expired. Please sign in again.')
    }
  }
  return Promise.reject(error)
})

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\blockers.api.ts

````
import { z } from 'zod'
import { api } from './axios'
import { decode } from './decode'
import { blockerSchema } from '../types/api'

export const blockersApi = {
  list: (taskId: number, signal?: AbortSignal) => decode(api.get<unknown>(`/tasks/${taskId}/blockers`, { signal }), z.array(blockerSchema)),
  create: (taskId: number, description: string) => decode(api.post<unknown>(`/tasks/${taskId}/blockers`, { description }), blockerSchema),
  resolve: (taskId: number, blockerId: number, isResolved: boolean) => decode(api.patch<unknown>(`/tasks/${taskId}/blockers/${blockerId}`, { is_resolved: isResolved }), blockerSchema),
  remove: async (taskId: number, blockerId: number) => { await api.delete(`/tasks/${taskId}/blockers/${blockerId}`) },
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\dashboard.api.ts

````
import { api } from './axios'
import { decode } from './decode'
import { priorityBreakdownSchema, statusBreakdownSchema, summarySchema, taskPageSchema } from '../types/api'

export const dashboardApi = {
  summary: (signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/summary', { signal }), summarySchema),
  statuses: (signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/status-breakdown', { signal }), statusBreakdownSchema),
  priorities: (signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/priority-breakdown', { signal }), priorityBreakdownSchema),
  overdue: (page = 1, pageSize = 10, signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/overdue', { params: { page, page_size: pageSize }, signal }), taskPageSchema),
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\decode.ts

````
import type { AxiosResponse } from 'axios'
import type { ZodType } from 'zod'

export async function decode<T>(request: Promise<AxiosResponse<unknown>>, schema: ZodType<T>): Promise<T> {
  const response = await request
  const result = schema.safeParse(response.data)
  if (!result.success) throw new Error('The server returned an unexpected response. Please contact support with the request details.')
  return result.data
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\tasks.api.ts

````
import { api } from './axios'
import { decode } from './decode'
import { taskPageSchema, taskSchema } from '../types/api'
import type { TaskInput, TaskQuery } from '../types/api'

export const tasksApi = {
  list: (params: TaskQuery = {}, signal?: AbortSignal) => decode(api.get<unknown>('/tasks', { params, signal }), taskPageSchema),
  detail: (id: number, signal?: AbortSignal) => decode(api.get<unknown>(`/tasks/${id}`, { signal }), taskSchema),
  create: (body: TaskInput) => decode(api.post<unknown>('/tasks', body), taskSchema),
  update: (id: number, body: Partial<TaskInput>) => decode(api.patch<unknown>(`/tasks/${id}`, body), taskSchema),
  remove: async (id: number) => { await api.delete(`/tasks/${id}`) },
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\charts\DistributionChart.tsx

````
import { Bar, BarChart, CartesianGrid, Cell, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { EmptyState } from '../ui/States'

type Item = { name: string; count: number; color: string }
export default function DistributionChart({ items, kind = 'donut', label }: { items: Item[]; kind?: 'donut' | 'bar'; label: string }) {
  if (!items.some(item => item.count > 0)) return <EmptyState title="Ready when you are" description="Create tasks to see how your work is distributed." />
  return <div><div className="h-56 min-w-0" role="img" aria-label={label}>
    <ResponsiveContainer width="100%" height="100%" minWidth={0}>{kind === 'donut' ? <PieChart><Pie data={items} dataKey="count" nameKey="name" innerRadius={63} outerRadius={87} paddingAngle={3} stroke="none" isAnimationActive={false}>{items.map(item => <Cell key={item.name} fill={item.color} />)}</Pie><Tooltip /></PieChart> :
      <BarChart data={items} margin={{ top: 12, left: -28, right: 0, bottom: 0 }}><CartesianGrid vertical={false} stroke="#f1f5f9" /><XAxis dataKey="name" axisLine={false} tickLine={false} fontSize={11} tick={{ fill: '#64748b' }} /><YAxis allowDecimals={false} axisLine={false} tickLine={false} fontSize={11} tick={{ fill: '#94a3b8' }} /><Tooltip cursor={{ fill: '#f8fafc' }} /><Bar dataKey="count" name="Tasks" radius={[5, 5, 0, 0]} maxBarSize={38} isAnimationActive={false}>{items.map(item => <Cell key={item.name} fill={item.color} />)}</Bar></BarChart>}</ResponsiveContainer></div>
    <ul className="mt-3 flex flex-wrap justify-center gap-x-5 gap-y-2">{items.map(item => <li key={item.name} className="flex items-center gap-2 text-[11px] text-slate-500"><span className="h-2 w-2 rounded-full" style={{ backgroundColor: item.color }} aria-hidden="true" />{item.name}<strong className="font-semibold text-slate-800">{item.count}</strong></li>)}</ul></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\common\ErrorBoundary.tsx

````
import { Component } from 'react'
import type { ReactNode } from 'react'
import { Button } from '../ui/Button'

export class ErrorBoundary extends Component<{ children: ReactNode }, { failed: boolean }> {
  state = { failed: false }
  static getDerivedStateFromError() { return { failed: true } }
  render() {
    if (this.state.failed) return <main className="mx-auto max-w-xl p-8"><h1 className="text-2xl font-semibold">We couldn’t display this page</h1>
      <p className="my-4 text-slate-600">Reload the application to recover.</p><Button onClick={() => window.location.reload()}>Reload application</Button></main>
    return this.props.children
  }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\layout\DashboardLayout.tsx

````
import { useEffect, useRef, useState } from 'react'
import { Outlet, useLocation } from 'react-router-dom'
import { LogOut } from 'lucide-react'
import Sidebar from './Sidebar'
import Header from './Header'
import { Brand, Navigation } from './Navigation'
import { Dialog } from '../ui/Dialog'
import { Button } from '../ui/Button'

export default function DashboardLayout({ userName, onLogout }: { userName?: string; onLogout?: () => void }) {
  const [menuOpen, setMenuOpen] = useState(false)
  const main = useRef<HTMLElement>(null)
  const { pathname } = useLocation()
  useEffect(() => { main.current?.focus(); window.scrollTo(0, 0) }, [pathname])
  useEffect(() => {
    const media = window.matchMedia('(min-width: 1024px)')
    const change = () => { if (media.matches) setMenuOpen(false) }
    media.addEventListener('change', change)
    return () => media.removeEventListener('change', change)
  }, [])
  return <div className="app-shell"><a href="#main-content" className="skip-link">Skip to content</a><Sidebar onLogout={onLogout} />
    <div className="app-body"><Header onOpenMenu={() => setMenuOpen(true)} userName={userName} />
      <main id="main-content" tabIndex={-1} ref={main} className="main-content"><div className="mx-auto w-full max-w-[1480px]"><Outlet /></div></main>
      <footer className="app-footer"><span>Task Intelligence</span><span>A little clarity. A lot of progress.</span></footer></div>
    <Dialog open={menuOpen} onClose={() => setMenuOpen(false)} title="Workspace" drawer>
      <div className="mb-7"><Brand /></div><Navigation onNavigate={() => setMenuOpen(false)} />
      {onLogout && <Button variant="ghost" className="mt-8 w-full justify-start" onClick={() => { setMenuOpen(false); onLogout() }}><LogOut size={17} />Sign out</Button>}</Dialog></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\layout\Header.tsx

````
import { ChevronRight, Menu, UserRound } from 'lucide-react'
import { Link, useLocation } from 'react-router-dom'
import { Button } from '../ui/Button'

export default function Header({ onOpenMenu, userName }: { onOpenMenu: () => void; userName?: string }) {
  const { pathname } = useLocation()
  const section = pathname.startsWith('/tasks') ? 'My tasks' : pathname.startsWith('/blockers') ? 'Blockers' : pathname.startsWith('/activities') ? 'Activity' : pathname.startsWith('/insights') ? 'AI insights' : pathname.startsWith('/account') ? 'Account' : pathname.startsWith('/overdue') ? 'Overdue tasks' : 'Overview'
  return <header className="app-header"><div className="flex min-w-0 items-center gap-3">
    <Button variant="ghost" className="icon-button lg:hidden" aria-label="Open navigation" aria-haspopup="dialog" onClick={onOpenMenu}><Menu size={21} /></Button>
    <span className="hidden text-sm text-slate-400 sm:inline">Workspace</span><ChevronRight className="hidden text-slate-300 sm:block" size={14} aria-hidden="true" />
    <span className="truncate text-sm font-medium text-slate-700">{section}</span></div>
    {userName ? <Link to="/account" className="account-link" aria-label={`Account for ${userName}`}><span className="hidden max-w-48 truncate text-sm text-slate-600 sm:inline">{userName}</span>
      <span className="avatar">{userName.trim().charAt(0).toUpperCase() || <UserRound size={18} />}</span></Link> : <span className="text-xs text-slate-500">Personal workspace</span>}</header>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\layout\Navigation.tsx

````
import { Activity, BrainCircuit, CheckSquare, CircleAlert, LayoutDashboard, Sparkles } from 'lucide-react'
import { NavLink } from 'react-router-dom'

const items = [
  { label: 'Overview', to: '/', icon: LayoutDashboard },
  { label: 'My tasks', to: '/tasks', icon: CheckSquare },
  { label: 'Blockers', to: '/blockers', icon: CircleAlert },
  { label: 'Activity', to: '/activities', icon: Activity },
  { label: 'AI insights', to: '/insights', icon: Sparkles },
]

export function Brand() {
  return <div className="flex items-center gap-3"><div className="brand-icon"><BrainCircuit size={23} aria-hidden="true" /></div>
    <div><p className="text-sm font-bold tracking-tight text-slate-900">Task Intelligence</p><p className="mt-0.5 text-[11px] font-medium text-slate-400">A clearer way to work</p></div></div>
}

export function Navigation({ onNavigate }: { onNavigate?: () => void }) {
  return <nav aria-label="Workspace navigation" className="space-y-1">{items.map(({ label, to, icon: Icon }) =>
    <NavLink key={to} to={to} end={to === '/'} onClick={onNavigate} className={({ isActive }) => `nav-link ${isActive ? 'nav-link-active' : ''}`}>
      <Icon size={19} aria-hidden="true" /><span>{label}</span></NavLink>)}</nav>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\layout\Sidebar.tsx

````
import { LogOut } from 'lucide-react'
import { Brand, Navigation } from './Navigation'
import { Button } from '../ui/Button'

export default function Sidebar({ onLogout }: { onLogout?: () => void }) {
  return <aside className="desktop-sidebar"><div className="px-6 py-7"><Brand /></div>
    <div className="flex-1 px-4 py-4"><p className="eyebrow mb-4 px-3">Your workspace</p><Navigation /></div>
    <div className="m-4 rounded-xl border border-indigo-100 bg-indigo-50/60 p-4"><p className="text-xs font-semibold text-indigo-900">Make room for focused work</p>
      <p className="mt-2 text-xs leading-5 text-slate-500">Keep your priorities clear and your next step in sight.</p></div>
    {onLogout && <div className="border-t border-slate-100 p-4"><Button variant="ghost" className="w-full justify-start" onClick={onLogout}><LogOut size={17} aria-hidden="true" />Sign out</Button></div>}</aside>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\ui\Button.tsx

````
import { LoaderCircle } from 'lucide-react'
import type { ButtonHTMLAttributes } from 'react'

type Props = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: 'primary' | 'secondary' | 'danger' | 'ghost'
  busy?: boolean
}

export function Button({ variant = 'primary', busy = false, disabled, children, className = '', type = 'button', ...props }: Props) {
  return <button {...props} type={type} disabled={disabled || busy} aria-busy={busy || undefined}
    className={`btn btn-${variant} ${className}`}>
    {busy && <LoaderCircle size={16} className="animate-spin" aria-hidden="true" />}{children}
  </button>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\ui\Dialog.tsx

````
import { useEffect, useId, useRef } from 'react'
import type { ReactNode } from 'react'
import { X } from 'lucide-react'
import { Button } from './Button'

export function Dialog({ open, onClose, title, description, children, busy = false, drawer = false }: {
  open: boolean; onClose: () => void; title: string; description?: string; children: ReactNode; busy?: boolean; drawer?: boolean
}) {
  const ref = useRef<HTMLDialogElement>(null)
  const titleId = useId()
  const descriptionId = useId()
  useEffect(() => {
    const element = ref.current
    if (!element) return
    if (open && !element.open) element.showModal()
    if (!open && element.open) element.close()
    if (!open) return
    const previousOverflow = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    return () => { document.body.style.overflow = previousOverflow; element.close() }
  }, [open])
  return <dialog ref={ref} aria-labelledby={titleId} aria-describedby={description ? descriptionId : undefined}
    className={`dialog ${drawer ? 'dialog-drawer' : ''}`} onCancel={e => { e.preventDefault(); if (!busy) onClose() }}
    onClick={e => { if (e.target === e.currentTarget && !busy) onClose() }}>
    <div className="dialog-inner"><div className="flex items-start justify-between gap-4"><div><h2 id={titleId} className="text-lg font-semibold text-slate-900">{title}</h2>
      {description && <p id={descriptionId} className="mt-1 text-sm leading-6 text-slate-500">{description}</p>}</div>
      <Button variant="ghost" className="icon-button shrink-0" onClick={onClose} disabled={busy} aria-label="Close dialog"><X size={19} /></Button></div>
      <div className="mt-5">{children}</div></div></dialog>
}

export function ConfirmDialog({ open, onClose, onConfirm, title, description, busy, error }: {
  open: boolean; onClose: () => void; onConfirm: () => void; title: string; description: string; busy?: boolean; error?: ReactNode
}) {
  return <Dialog open={open} onClose={onClose} title={title} description={description} busy={busy}>
    {error}<div className="mt-6 flex flex-wrap justify-end gap-3"><Button variant="secondary" onClick={onClose} disabled={busy} autoFocus>Cancel</Button>
      <Button variant="danger" onClick={onConfirm} busy={busy}>Delete permanently</Button></div></Dialog>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\ui\States.tsx

````
import { AlertCircle, Inbox, RefreshCw } from 'lucide-react'
import type { ReactNode } from 'react'
import { Button } from './Button'
import { errorMessage, requestId } from '../../lib/errors'

export function EmptyState({ title, description, action, icon }: { title: string; description: string; action?: ReactNode; icon?: ReactNode }) {
  return <div className="empty-state"><div className="empty-icon">{icon ?? <Inbox size={24} aria-hidden="true" />}</div><h3>{title}</h3>
    <p>{description}</p>{action && <div className="mt-5">{action}</div>}</div>
}

export function ErrorState({ error, retry }: { error: unknown; retry?: () => void }) {
  const id = requestId(error)
  return <div className="error-state" role="alert"><AlertCircle className="shrink-0" size={20} aria-hidden="true" /><div className="min-w-0 flex-1"><h3>Something needs attention</h3>
    <p className="mt-1 break-words text-sm">{errorMessage(error)}</p>{id && <p className="mt-2 break-all text-xs">Reference: {id}</p>}
    {retry && <Button variant="secondary" onClick={retry} className="mt-3"><RefreshCw size={14} aria-hidden="true" />Try again</Button>}</div></div>
}

export function Skeleton({ className = '' }: { className?: string }) {
  return <div aria-hidden="true" className={`skeleton ${className}`} />
}

export function PageSkeleton() {
  return <div role="status" aria-label="Loading page" className="space-y-6"><span className="sr-only">Loading…</span><Skeleton className="h-10 w-48" />
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{[0, 1, 2, 3].map(i => <Skeleton key={i} className="h-32" />)}</div><Skeleton className="h-72" /></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\ui\Surface.tsx

````
import type { ReactNode } from 'react'

export function Card({ children, className = '' }: { children: ReactNode; className?: string }) {
  return <section className={`card ${className}`}>{children}</section>
}

export function PageHeading({ eyebrow, title, description, action }: { eyebrow?: string; title: string; description: string; action?: ReactNode }) {
  return <div className="page-heading"><div>{eyebrow && <p className="eyebrow">{eyebrow}</p>}
    <h1>{title}</h1><p className="mt-2 max-w-2xl text-sm leading-6 text-slate-500">{description}</p></div>
    {action && <div className="flex shrink-0 flex-wrap gap-2">{action}</div>}</div>
}

export function Field({ label, htmlFor, error, hint, children }: { label: string; htmlFor: string; error?: string; hint?: string; children: ReactNode }) {
  return <div className="field"><label htmlFor={htmlFor}>{label}</label>{children}
    {hint && <p id={`${htmlFor}-hint`} className="text-xs leading-5 text-slate-500">{hint}</p>}
    {error && <p id={`${htmlFor}-error`} className="text-sm text-red-700" role="alert">{error}</p>}</div>
}

export function Progress({ value }: { value: number }) {
  return <div className="flex min-w-24 items-center gap-3"><div role="progressbar" aria-label="Task progress" aria-valuemin={0} aria-valuemax={100} aria-valuenow={value} className="h-1.5 flex-1 overflow-hidden rounded-full bg-slate-100">
    <div className="h-full rounded-full bg-indigo-500" style={{ width: `${Math.min(100, Math.max(0, value))}%` }} /></div><span className="text-xs tabular-nums text-slate-500">{value}%</span></div>
}

export function Pagination({ page, totalPages, total, busy, onChange }: { page: number; totalPages: number; total: number; busy?: boolean; onChange: (page: number) => void }) {
  return <nav aria-label="Pagination" className="pagination"><span className="text-sm text-slate-500">{total.toLocaleString()} results · Page {page} of {Math.max(1, totalPages)}</span>
    <div className="flex gap-2"><button className="btn btn-secondary" disabled={page <= 1 || busy} onClick={() => onChange(page - 1)}>Previous</button>
      <button className="btn btn-secondary" disabled={page >= totalPages || busy} onClick={() => onChange(page + 1)}>Next</button></div></nav>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\ui\toast-context.ts

````
import { createContext, useContext } from 'react'

export type Notice = { id: number; message: string; tone: 'success' | 'error' }
export const ToastContext = createContext<(message: string, tone?: Notice['tone']) => void>(() => {})
export function useToast() { return useContext(ToastContext) }

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\components\ui\ToastProvider.tsx

````
import { useCallback, useEffect, useRef, useState } from 'react'
import type { ReactNode } from 'react'
import { CheckCircle2, AlertCircle, X } from 'lucide-react'
import { ToastContext } from './toast-context'
import type { Notice } from './toast-context'

function Toast({ notice, dismiss }: { notice: Notice; dismiss: (id: number) => void }) {
  useEffect(() => { const timer = setTimeout(() => dismiss(notice.id), 7000); return () => clearTimeout(timer) }, [notice.id, dismiss])
  return <div className={`toast toast-${notice.tone}`} role={notice.tone === 'error' ? 'alert' : 'status'}>
    {notice.tone === 'success' ? <CheckCircle2 size={19} className="shrink-0 text-emerald-600" /> : <AlertCircle size={19} className="shrink-0 text-red-600" />}
    <p className="min-w-0 flex-1 break-words text-sm">{notice.message}</p><button className="rounded p-1" aria-label="Dismiss notification" onClick={() => dismiss(notice.id)}><X size={16} /></button></div>
}

export function ToastProvider({ children }: { children: ReactNode }) {
  const [notices, setNotices] = useState<Notice[]>([])
  const counter = useRef(0)
  const notify = useCallback((message: string, tone: Notice['tone'] = 'success') => {
    setNotices(items => [...items.slice(-3), { id: ++counter.current, message, tone }])
  }, [])
  const dismiss = useCallback((id: number) => setNotices(items => items.filter(item => item.id !== id)), [])
  return <ToastContext.Provider value={notify}>{children}<div className="toast-region" aria-label="Notifications">{notices.map(notice => <Toast key={notice.id} notice={notice} dismiss={dismiss} />)}</div></ToastContext.Provider>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\activities\ActivitiesPage.tsx

````
import { useState } from 'react'
import { RefreshCw } from 'lucide-react'
import { activitiesApi } from '../../api/activities.api'
import { useApiQuery } from '../../hooks/useApiQuery'
import { Card, Field, PageHeading } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'
import { ErrorState, PageSkeleton } from '../../components/ui/States'
import { ActivityFeed } from './ActivityFeed'

export default function ActivitiesPage() {
  const [limit, setLimit] = useState(20)
  const query = useApiQuery(['activities', limit], signal => activitiesApi.recent(limit, signal))
  return <div className="space-y-6"><PageHeading eyebrow="A record of progress" title="Activity" description="Recent task changes and blocker updates across your workspace." action={<Button variant="secondary" onClick={() => { void query.refetch() }} busy={query.isFetching}><RefreshCw size={16} />Refresh</Button>} />
    <Card><div className="mb-5 flex flex-wrap items-end justify-between gap-4"><div><h2 className="section-title">Recent activity</h2><p className="mt-2 text-xs leading-5 text-slate-500">The latest updates, newest first. Open a task to see its own history.</p></div><Field label="Show latest" htmlFor="activity-limit"><select className="input" id="activity-limit" value={limit} onChange={e => setLimit(Number(e.target.value))}><option value={20}>20 updates</option><option value={50}>50 updates</option><option value={100}>100 updates</option></select></Field></div>
      {query.isPending ? <PageSkeleton /> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : <ActivityFeed items={query.data} />}
      {query.data?.length === limit && <p className="mt-5 text-xs text-slate-500">Showing the latest {limit} updates. Older history is available within each task, up to 100 updates.</p>}</Card></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\activities\ActivityFeed.tsx

````
import { Link } from 'react-router-dom'
import { Activity as ActivityIcon } from 'lucide-react'
import type { Activity } from '../../types/api'
import { dateTime } from '../../lib/format'
import { EmptyState } from '../../components/ui/States'

export function ActivityFeed({ items, compact = false }: { items: Activity[]; compact?: boolean }) {
  if (!items.length) return <EmptyState title="Your story starts here" description="Task changes and blocker updates will appear in your activity history." icon={<ActivityIcon size={24} />} />
  return <ol className="divide-y divide-slate-100">{items.map(item => <li key={item.id} className="flex min-w-0 gap-3 py-4"><span className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-full border border-indigo-100 bg-indigo-50 text-indigo-500"><ActivityIcon size={14} aria-hidden="true" /></span>
    <div className="min-w-0 flex-1"><div className="flex flex-wrap items-start justify-between gap-2"><p className="break-words text-sm font-medium capitalize text-slate-700">{item.activity_type.toLowerCase().replaceAll('_', ' ')}</p><time dateTime={item.created_at} className="text-[11px] text-slate-400">{dateTime(item.created_at, true)}</time></div>
      <Link to={`/tasks/${item.task_id}`} className="mt-1 inline-block text-xs text-indigo-600 hover:underline">Task #{item.task_id}</Link>
      {item.description && <p className="mt-2 whitespace-pre-wrap break-words text-xs leading-5 text-slate-500">{item.description}</p>}
      {!compact && (item.old_value !== null || item.new_value !== null) && <details className="mt-2 text-xs text-slate-500"><summary className="cursor-pointer py-1">View change details</summary><dl className="mt-2 grid gap-2 rounded-lg bg-slate-50 p-3"><div><dt className="font-medium">Previous value</dt><dd className="mt-1 whitespace-pre-wrap break-all">{item.old_value ?? 'Not set'}</dd></div><div><dt className="font-medium">New value</dt><dd className="mt-1 whitespace-pre-wrap break-all">{item.new_value ?? 'Not set'}</dd></div></dl></details>}
    </div></li>)}</ol>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\ai-insights\InsightsPage.tsx

````
import { Sparkles } from 'lucide-react'
import { Card, PageHeading } from '../../components/ui/Surface'
import { EmptyState } from '../../components/ui/States'

export function InsightsUnavailable() {
  return <EmptyState title="Insights are not available yet" description="AI recommendations will appear here when insight generation and retrieval are available for your workspace." icon={<Sparkles size={24} />} />
}
export default function InsightsPage() {
  return <div className="space-y-6"><PageHeading eyebrow="A smarter perspective" title="AI insights" description="A place for recommendations, risks, and opportunities to improve your work." /><Card><InsightsUnavailable /></Card></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\auth\AccountPage.tsx

````
import { useAuth } from './useAuth'
import { session } from './session'
import { Card, PageHeading } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'

export default function AccountPage() {
  const { user } = useAuth()
  if (!user) return null
  return <div className="space-y-6"><PageHeading title="Your account" description="Your personal workspace and sign-in details." /><Card><dl className="grid gap-6 sm:grid-cols-2"><div><dt className="text-xs text-slate-400">Name</dt><dd className="mt-2 break-words text-sm font-medium">{user.full_name}</dd></div><div><dt className="text-xs text-slate-400">Email</dt><dd className="mt-2 break-all text-sm font-medium">{user.email}</dd></div><div><dt className="text-xs text-slate-400">Sign-in method</dt><dd className="mt-2 text-sm font-medium">Google</dd></div><div><dt className="text-xs text-slate-400">Account status</dt><dd className="mt-2 text-sm font-medium">{user.is_active ? 'Active' : 'Inactive'}</dd></div></dl><div className="mt-8 border-t border-slate-100 pt-6"><p className="mb-4 text-xs leading-6 text-slate-500">Signing out clears this workspace’s session and cached data from the application.</p><Button variant="secondary" onClick={() => { window.google?.accounts.id.disableAutoSelect(); session.clear() }}>Sign out</Button></div></Card></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\auth\AuthProvider.tsx

````
import { useEffect } from 'react'
import type { ReactNode } from 'react'
import { useAuth } from './useAuth'
import { session, tokenExpiresAt } from './session'

export function AuthProvider({ children }: { children: ReactNode }) {
  const { user } = useAuth()
  useEffect(() => {
    const token = session.getToken()
    if (!user || !token) return
    const expires = tokenExpiresAt(token)
    if (!expires) { session.clear('Please sign in again. The session expiry could not be read.'); return }
    const expire = () => { if (Date.now() >= expires) session.clear('Your session expired. Please sign in again.') }
    const timer = setTimeout(expire, Math.max(0, expires - Date.now()))
    const check = () => { if (document.visibilityState === 'visible') expire() }
    document.addEventListener('visibilitychange', check)
    return () => { clearTimeout(timer); document.removeEventListener('visibilitychange', check) }
  }, [user])
  return children
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\auth\google.ts

````
type Credential = { credential: string }
type GoogleIdentity = {
  initialize: (options: { client_id: string; callback: (response: Credential) => void; auto_select: boolean; ux_mode: 'popup' }) => void
  renderButton: (element: HTMLElement, options: { theme: string; size: string; shape: string; width: number; text: string }) => void
  prompt: () => void
  cancel: () => void
  disableAutoSelect: () => void
}
declare global { interface Window { google?: { accounts: { id: GoogleIdentity } } } }
let loading: Promise<GoogleIdentity> | undefined
let callback: ((credential: string) => void) | undefined
let initialized = false

export function loadGoogle(): Promise<GoogleIdentity> {
  if (window.google?.accounts.id) return Promise.resolve(window.google.accounts.id)
  if (loading) return loading
  loading = new Promise((resolve, reject) => {
    const script = document.createElement('script')
    script.src = 'https://accounts.google.com/gsi/client'
    script.async = true
    script.defer = true
    const timer = setTimeout(() => { loading = undefined; script.remove(); reject(new Error('Google sign-in took too long to load. Check your connection and retry.')) }, 15000)
    script.onload = () => {
      clearTimeout(timer)
      if (window.google?.accounts.id) resolve(window.google.accounts.id)
      else { loading = undefined; reject(new Error('Google sign-in is unavailable. Please reload and try again.')) }
    }
    script.onerror = () => { clearTimeout(timer); loading = undefined; script.remove(); reject(new Error('Google sign-in could not load. Check your connection or browser content blocker.')) }
    document.head.appendChild(script)
  })
  return loading
}

export async function initializeGoogle(onCredential: (credential: string) => void) {
  const clientId = import.meta.env.VITE_GOOGLE_CLIENT_ID
  if (!clientId) throw new Error('Google sign-in is not configured. Set the public VITE_GOOGLE_CLIENT_ID to match the backend.')
  callback = onCredential
  const google = await loadGoogle()
  if (!initialized) {
    google.initialize({ client_id: clientId, callback: result => callback?.(result.credential), auto_select: true, ux_mode: 'popup' })
    initialized = true
  }
  return google
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\auth\LoginPage.tsx

````
import { useEffect, useRef, useState } from 'react'
import { Navigate, useLocation } from 'react-router-dom'
import { ArrowRight, CheckCircle2, Layers3, ShieldCheck } from 'lucide-react'
import { Brand } from '../../components/layout/Navigation'
import { Button } from '../../components/ui/Button'
import { ErrorState } from '../../components/ui/States'
import { authApi } from '../../api/auth.api'
import { initializeGoogle } from './google'
import { session } from './session'
import { useAuth } from './useAuth'

export default function LoginPage() {
  const { user, reason, checking } = useAuth()
  const [error, setError] = useState<unknown>(null)
  const [attempt, setAttempt] = useState(0)
  const [ready, setReady] = useState(false)
  const button = useRef<HTMLDivElement>(null)
  const pending = useRef(false)
  const location = useLocation()
  const from: unknown = location.state?.from
  const destination = typeof from === 'string' && from.startsWith('/') && !from.startsWith('//') && !from.startsWith('/login') ? from : '/'
  useEffect(() => {
    let active = true
    let observer: ResizeObserver | undefined
    const signIn = async (credential: string) => {
      if (!active || pending.current) return
      pending.current = true
      const generation = session.begin()
      setError(null)
      try {
        const response = await authApi.login(credential)
        if (!session.isCurrent(generation)) return
        session.setToken(response.access_token, generation)
        const currentUser = await authApi.me()
        if (!currentUser.is_active) throw new Error('Your account is inactive.')
        session.complete(currentUser, generation)
      } catch (failure) {
        if (session.isCurrent(generation)) session.clear()
        if (active) setError(failure)
      } finally { pending.current = false }
    }
    void initializeGoogle(credential => { void signIn(credential) }).then(google => {
      if (!active || !button.current) return
      const host = button.current
      let lastWidth = 0
      const renderButton = () => {
        const width = Math.floor(Math.min(320, host.clientWidth))
        if (width < 200 || width === lastWidth) return
        lastWidth = width
        host.replaceChildren()
        google.renderButton(host, { theme: 'outline', size: 'large', shape: 'rectangular', width, text: 'continue_with' })
      }
      renderButton()
      observer = new ResizeObserver(renderButton)
      observer.observe(host)
      setReady(true)
      // Browsers may decline One Tap; the sign-in button remains available.
      try { if (sessionStorage.getItem('task-intelligence:returning')) google.prompt() } catch { /* Storage may be unavailable. */ }
    }).catch(failure => { if (active) setError(failure) })
    return () => { active = false; observer?.disconnect(); window.google?.accounts.id.cancel() }
  }, [attempt])
  if (user) return <Navigate to={destination} replace />
  return <main className="login-page"><div className="login-story"><Brand /><div className="my-auto py-12"><span className="eyebrow text-indigo-500">Less noise. More momentum.</span>
    <h2 className="mt-5 max-w-lg text-4xl font-bold leading-tight tracking-tight sm:text-5xl">Your work, with<br /><span className="text-indigo-600">a clearer direction.</span></h2>
    <p className="mt-6 max-w-md text-base leading-7 text-slate-500">Bring tasks, progress, and blockers into one calm workspace. See what matters, and make your next move.</p>
    <div className="mt-10 space-y-5">{[[Layers3, 'Everything in one place', 'Organize priorities without losing the bigger picture.'], [CheckCircle2, 'Progress you can see', 'Track the work that moves you forward.'], [ShieldCheck, 'A workspace of your own', 'Your tasks and activity stay tied to your account.']].map(([Icon, title, text]) => {
      const FeatureIcon = Icon as typeof Layers3
      return <div className="flex gap-4" key={String(title)}><div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-white text-indigo-500 shadow-sm"><FeatureIcon size={20} aria-hidden="true" /></div><div><h2 className="text-sm font-semibold">{String(title)}</h2><p className="mt-1 text-xs leading-5 text-slate-500">{String(text)}</p></div></div>
    })}</div></div><p className="text-xs text-slate-400">Task Intelligence · Built for focused work</p></div>
    <div className="login-panel"><div className="min-w-0 w-full max-w-sm"><div className="mb-12 lg:hidden"><Brand /></div><div className="mb-6 flex h-11 w-11 items-center justify-center rounded-xl border border-indigo-100 bg-indigo-50 text-indigo-600"><ArrowRight size={22} /></div>
      <h1 className="text-2xl font-semibold tracking-tight text-slate-900">Welcome to your workspace</h1><p className="mt-3 text-sm leading-6 text-slate-500">Sign in with Google to pick up where you left off.</p>
      {reason && <p className="info-banner mt-5" role="status">{reason}</p>}
      <div ref={button} className={`mt-8 min-h-11 ${checking ? 'pointer-events-none opacity-50' : ''}`} aria-busy={checking} />
      {!ready && !error && <p className="text-sm text-slate-500" role="status">Loading Google sign-in…</p>}
      {checking && <p className="mt-3 text-sm text-indigo-600" role="status">Verifying your account…</p>}
      {error != null && <div className="mt-5"><ErrorState error={error} retry={() => { setError(null); setReady(false); setAttempt(value => value + 1) }} /></div>}
      <p className="mt-8 border-t border-slate-100 pt-6 text-xs leading-6 text-slate-400">Your session is kept in this tab’s memory. After a reload, Google may ask you to sign in again.</p>
      <Button variant="ghost" className="mt-4 px-0 text-xs" onClick={() => window.location.reload()}>Having trouble? Reload sign-in</Button>
    </div></div></main>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\auth\ProtectedLayout.tsx

````
import { Navigate, useLocation } from 'react-router-dom'
import DashboardLayout from '../../components/layout/DashboardLayout'
import { useAuth } from './useAuth'
import { session } from './session'
import { PageSkeleton } from '../../components/ui/States'

export default function ProtectedLayout() {
  const { user, checking } = useAuth()
  const location = useLocation()
  if (checking) return <main className="mx-auto max-w-6xl p-6"><PageSkeleton /></main>
  if (!user) return <Navigate to="/login" replace state={{ from: location.pathname + location.search }} />
  return <DashboardLayout userName={user.full_name} onLogout={() => { window.google?.accounts.id.disableAutoSelect(); session.clear() }} />
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\auth\session.ts

````
import type { User } from '../../types/api'
import { queryClient } from '../../lib/query-client'

type Snapshot = { user: User | null; reason: string; checking: boolean }
let snapshot: Snapshot = { user: null, reason: '', checking: false }
let token: string | null = null
let generation = 0
const listeners = new Set<() => void>()
function publish(next: Snapshot) { snapshot = next; listeners.forEach(listener => listener()) }
export const session = {
  subscribe(listener: () => void) { listeners.add(listener); return () => { listeners.delete(listener) } },
  getSnapshot: () => snapshot,
  getToken: () => token,
  begin() { const current = ++generation; publish({ user: null, reason: '', checking: true }); return current },
  isCurrent: (current: number) => generation === current,
  setToken(next: string, current: number) { if (generation === current) token = next },
  complete(user: User, current: number) {
    if (generation !== current) return
    if (typeof window !== 'undefined') { try { sessionStorage.setItem('task-intelligence:returning', '1') } catch { /* No credential is persisted. */ } }
    publish({ user, reason: '', checking: false })
  },
  clear(reason = '') {
    ++generation; token = null
    if (typeof window !== 'undefined') { try { sessionStorage.removeItem('task-intelligence:returning') } catch { /* Storage may be unavailable. */ } }
    void queryClient.cancelQueries()
    queryClient.clear()
    publish({ user: null, reason, checking: false })
  },
}

// Decoding exp schedules local logout only. The backend verifies authenticity.
export function tokenExpiresAt(value: string): number | null {
  try {
    const part = value.split('.')[1]
    if (!part) return null
    const payload: unknown = JSON.parse(atob(part.replace(/-/g, '+').replace(/_/g, '/')))
    return payload && typeof payload === 'object' && 'exp' in payload && typeof payload.exp === 'number' ? payload.exp * 1000 : null
  } catch { return null }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\auth\useAuth.ts

````
import { useSyncExternalStore } from 'react'
import { session } from './session'

export function useAuth() { return useSyncExternalStore(session.subscribe, session.getSnapshot, session.getSnapshot) }

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\blockers\blocker-form.ts

````
import { z } from 'zod'
export const blockerFormSchema = z.object({ description: z.string().trim().min(1, 'Describe what is blocking this task.').max(2000, 'Use 2,000 characters or fewer.') })
export type BlockerFormValues = z.infer<typeof blockerFormSchema>

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\blockers\BlockerPanel.tsx

````
import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { Check, RotateCcw, Trash2 } from 'lucide-react'
import { blockersApi } from '../../api/blockers.api'
import { useApiQuery, useRefreshWorkspace } from '../../hooks/useApiQuery'
import { useToast } from '../../components/ui/toast-context'
import { Button } from '../../components/ui/Button'
import { ConfirmDialog } from '../../components/ui/Dialog'
import { Field } from '../../components/ui/Surface'
import { EmptyState, ErrorState, Skeleton } from '../../components/ui/States'
import { dateTime } from '../../lib/format'
import { validationErrors } from '../../lib/errors'
import type { Blocker } from '../../types/api'
import { blockerFormSchema } from './blocker-form'
import type { BlockerFormValues } from './blocker-form'

export function BlockerPanel({ taskId }: { taskId: number }) {
  const query = useApiQuery(['blockers', taskId], signal => blockersApi.list(taskId, signal))
  const refresh = useRefreshWorkspace()
  const notify = useToast()
  const [deleting, setDeleting] = useState<Blocker | null>(null)
  const { register, handleSubmit, reset, setError, formState: { errors } } = useForm<BlockerFormValues>({ resolver: zodResolver(blockerFormSchema), defaultValues: { description: '' } })
  const create = useMutation({ mutationFn: (description: string) => blockersApi.create(taskId, description), onSuccess: async () => { reset(); notify('Blocker added.'); await refresh() } })
  const resolve = useMutation({ mutationFn: (blocker: Blocker) => blockersApi.resolve(taskId, blocker.id, !blocker.is_resolved), onSuccess: async blocker => { notify(blocker.is_resolved ? 'Blocker resolved.' : 'Blocker reopened.'); await refresh() } })
  const remove = useMutation({ mutationFn: (id: number) => blockersApi.remove(taskId, id), onSuccess: async () => { setDeleting(null); notify('Blocker deleted.'); await refresh() } })
  const busy = create.isPending || resolve.isPending || remove.isPending
  const submit = handleSubmit(async values => {
    try { await create.mutateAsync(values.description) } catch (error) {
      for (const detail of validationErrors(error)) if (detail.field === 'description') setError('description', { type: 'server', message: detail.message })
    }
  })
  return <div className="space-y-5"><p className="text-xs leading-5 text-slate-500">Record what is in the way. Resolving a blocker leaves the task’s status unchanged.</p>
    {query.isPending ? <div role="status" aria-label="Loading blockers"><Skeleton className="h-24" /></div> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : query.data.length ? <ul className="divide-y divide-slate-100">{query.data.map(blocker => <li key={blocker.id} className="py-4"><div className="flex items-center gap-2"><span className={`badge ${blocker.is_resolved ? 'bg-emerald-50 text-emerald-700' : 'bg-amber-50 text-amber-800'}`}>{blocker.is_resolved ? 'Resolved' : 'Open'}</span><time className="text-[11px] text-slate-400" dateTime={blocker.created_at}>{dateTime(blocker.created_at)}</time></div>
      <p className="mt-3 whitespace-pre-wrap break-words text-sm leading-6 text-slate-700">{blocker.description}</p>{blocker.resolved_at && <p className="mt-2 text-xs text-slate-500">Resolved {dateTime(blocker.resolved_at, true)}</p>}
      <div className="mt-3 flex flex-wrap gap-2"><Button variant="secondary" disabled={busy} onClick={() => resolve.mutate(blocker)}>{blocker.is_resolved ? <RotateCcw size={14} /> : <Check size={14} />}{blocker.is_resolved ? 'Reopen' : 'Resolve'}</Button><Button variant="ghost" disabled={busy} aria-label={`Delete blocker: ${blocker.description.slice(0, 60)}`} onClick={() => { remove.reset(); setDeleting(blocker) }}><Trash2 size={15} />Delete</Button></div></li>)}</ul> : <EmptyState title="No blockers recorded" description="Add a blocker when something needs attention before this task can move forward." />}
    {resolve.error && <ErrorState error={resolve.error} />}
    <form noValidate onSubmit={submit} className="space-y-3 border-t border-slate-100 pt-5"><Field label="Add a blocker" htmlFor={`blocker-${taskId}`} error={errors.description?.message}><textarea id={`blocker-${taskId}`} rows={3} maxLength={2000} className="input" placeholder="What’s holding this task back?" {...register('description')} disabled={busy} aria-invalid={!!errors.description} aria-describedby={errors.description ? `blocker-${taskId}-error` : undefined} /></Field>
      {create.error && <ErrorState error={create.error} />}<Button type="submit" busy={create.isPending} disabled={busy}>Add blocker</Button></form>
    <ConfirmDialog open={!!deleting} title="Delete blocker?" description="This permanently removes the blocker. An activity entry will record its deletion." busy={remove.isPending} onClose={() => { setDeleting(null); remove.reset() }} onConfirm={() => { if (deleting) remove.mutate(deleting.id) }} error={remove.error ? <ErrorState error={remove.error} /> : undefined} /></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\blockers\BlockersPage.tsx

````
import { useSearchParams, Link } from 'react-router-dom'
import { Card, Field, PageHeading, Pagination } from '../../components/ui/Surface'
import { EmptyState, ErrorState, Skeleton } from '../../components/ui/States'
import { validId } from '../../lib/format'
import { useTasks, useTask } from '../tasks/queries'
import { BlockerPanel } from './BlockerPanel'

export default function BlockersPage() {
  const [params, setParams] = useSearchParams()
  const id = validId(params.get('task_id') ?? undefined)
  const rawPage = Number(params.get('page') ?? 1)
  const page = Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1
  const search = params.get('search')?.slice(0, 150) ?? ''
  const tasks = useTasks({ search: search || undefined, page, page_size: 20, sort_by: 'title', sort_order: 'asc' })
  const task = useTask(id)
  const change = (key: string, value: string) => setParams(previous => { const next = new URLSearchParams(previous); if (value) next.set(key, value); else next.delete(key); if (key === 'search') next.delete('page'); return next })
  return <div className="space-y-6"><PageHeading eyebrow="Clear the path" title="Blockers" description="Find a task, then track what it needs to move forward." />
    <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1fr)_minmax(0,1.4fr)]"><Card><h2 className="section-title mb-5">Choose a task</h2><form onSubmit={e => { e.preventDefault(); change('search', String(new FormData(e.currentTarget).get('search') ?? '').trim()) }}>
      <Field label="Find tasks" htmlFor="blocker-search"><div className="flex gap-2"><input key={search} id="blocker-search" name="search" className="input" defaultValue={search} maxLength={150} placeholder="Search tasks…" /><button className="btn btn-secondary" type="submit">Search</button></div></Field></form>
      <div className="mt-4">{tasks.isPending ? <Skeleton className="h-44" /> : tasks.isError ? <ErrorState error={tasks.error} retry={() => { void tasks.refetch() }} /> : <>{tasks.data.items.length ? <ul className="max-h-[440px] space-y-1 overflow-y-auto">{tasks.data.items.map(item => <li key={item.id}><button className={`w-full rounded-lg border p-3 text-left text-sm ${id === item.id ? 'border-indigo-200 bg-indigo-50 text-indigo-800' : 'border-transparent hover:bg-slate-50'}`} aria-pressed={id === item.id} onClick={() => change('task_id', String(item.id))}><span className="block break-words font-medium">{item.title}</span><span className="mt-1 block text-xs text-slate-400">#{item.id}</span></button></li>)}</ul> : <EmptyState title="No matching tasks" description="Create a task or adjust your search to find one." />}
        <div className="mt-4 border-t border-slate-100 pt-4"><Pagination page={page} total={tasks.data.total} totalPages={tasks.data.total_pages} onChange={next => change('page', String(next))} busy={tasks.isFetching} /></div></>}</div></Card>
      <Card>{!id ? <EmptyState title="What’s in the way?" description="Select a task to see its blockers, add context, or mark an issue resolved." /> : task.isPending ? <Skeleton className="h-44" /> : task.isError ? <ErrorState error={task.error} retry={() => { void task.refetch() }} /> : <><h2 className="section-title mb-2 break-words">{task.data.title}</h2><Link className="mb-5 inline-block text-xs text-indigo-600 hover:underline" to={`/tasks/${id}`}>View task details →</Link><BlockerPanel key={id} taskId={id} /></>}</Card></div></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\dashboard\DashboardPage.tsx

````
import { lazy, Suspense, useState } from 'react'
import { Link } from 'react-router-dom'
import { AlertTriangle, ArrowRight, CheckCircle2, Clock3, ListTodo, Plus, RefreshCw } from 'lucide-react'
import { dashboardApi } from '../../api/dashboard.api'
import { activitiesApi } from '../../api/activities.api'
import { useApiQuery, useRefreshWorkspace } from '../../hooks/useApiQuery'
import { useAuth } from '../auth/useAuth'
import { useTasks } from '../tasks/queries'
import { TaskTable } from '../tasks/TaskTable'
import { TaskEditor } from '../tasks/TaskEditor'
import { ActivityFeed } from '../activities/ActivityFeed'
import { Card, PageHeading, Progress } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'
import { EmptyState, ErrorState, Skeleton } from '../../components/ui/States'
import { priorityLabels, statusLabels } from '../../lib/format'

const DistributionChart = lazy(() => import('../../components/charts/DistributionChart'))
const statusColors = ['#a5b4fc', '#6366f1', '#fbbf24', '#34d399', '#cbd5e1']
const priorityColors = ['#cbd5e1', '#a5b4fc', '#818cf8', '#4f46e5']

export default function DashboardPage() {
  const { user } = useAuth()
  const [create, setCreate] = useState(false)
  const summary = useApiQuery(['summary'], dashboardApi.summary)
  const status = useApiQuery(['status-breakdown'], dashboardApi.statuses)
  const priority = useApiQuery(['priority-breakdown'], dashboardApi.priorities)
  const recent = useTasks({ page_size: 5, sort_by: 'created_at', sort_order: 'desc' })
  const activities = useApiQuery(['activities', 5], signal => activitiesApi.recent(5, signal))
  const overdue = useApiQuery(['overdue', 1, 5], signal => dashboardApi.overdue(1, 5, signal))
  const refresh = useRefreshWorkspace()
  const firstName = user?.full_name.trim().split(/\s+/)[0] || 'there'
  return <div className="space-y-6"><PageHeading eyebrow="Your workspace at a glance" title={`Let’s make progress, ${firstName}.`} description="A clear picture of your work, so you can focus on what comes next." action={<><Button variant="secondary" onClick={() => { void refresh() }} aria-label="Refresh dashboard"><RefreshCw size={16} /></Button><Button onClick={() => setCreate(true)}><Plus size={17} />Create task</Button></>} />
    {summary.isPending ? <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4" role="status" aria-label="Loading metrics">{[0, 1, 2, 3].map(i => <Skeleton key={i} className="h-36" />)}</div> : summary.isError ? <ErrorState error={summary.error} retry={() => { void summary.refetch() }} /> : <>
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{[
        { title: 'Total tasks', value: summary.data.total_tasks, icon: ListTodo, color: 'bg-indigo-50 text-indigo-600', note: 'Everything in your workspace' },
        { title: 'In progress', value: summary.data.in_progress_tasks, icon: Clock3, color: 'bg-blue-50 text-blue-600', note: 'Moving in the right direction' },
        { title: 'Completed', value: summary.data.completed_tasks, icon: CheckCircle2, color: 'bg-emerald-50 text-emerald-600', note: `${summary.data.completion_rate}% completion rate` },
        { title: 'Overdue', value: summary.data.overdue_tasks, icon: AlertTriangle, color: 'bg-amber-50 text-amber-600', note: 'Past their due date' },
      ].map(({ title, value, icon: Icon, color, note }) => <Card key={title}><div className="flex items-center justify-between"><p className="text-xs font-medium text-slate-500">{title}</p><span className={`rounded-lg p-2 ${color}`}><Icon size={17} aria-hidden="true" /></span></div><p className="metric-value">{value.toLocaleString()}</p><p className="mt-2 text-[11px] text-slate-400">{note}</p></Card>)}</div>
      <Card><dl className="grid grid-cols-2 gap-x-6 gap-y-5 sm:grid-cols-3 xl:grid-cols-5">{[
        ['To do', summary.data.todo_tasks], ['Blocked tasks', summary.data.blocked_tasks], ['Cancelled', summary.data.cancelled_tasks], ['Unresolved blockers', summary.data.unresolved_blockers], ['Average progress', `${summary.data.average_progress}%`],
      ].map(([label, value]) => <div key={label}><dt className="text-xs text-slate-500">{label}</dt><dd className="mt-2 text-lg font-semibold tabular-nums text-slate-800">{value}</dd></div>)}</dl></Card></>}
    <div className="grid gap-6 lg:grid-cols-2"><Card><h2 className="section-title">Task status</h2><p className="mt-1 text-xs text-slate-400">How your current workload is distributed</p><div className="mt-4">{status.isPending ? <Skeleton className="h-64" /> : status.isError ? <ErrorState error={status.error} retry={() => { void status.refetch() }} /> : <Suspense fallback={<Skeleton className="h-64" />}><DistributionChart label="Task counts by status; exact counts are listed below" items={status.data.map((item, i) => ({ name: statusLabels[item.status], count: item.count, color: statusColors[i % statusColors.length] }))} /></Suspense>}</div></Card>
      <Card><h2 className="section-title">Priority breakdown</h2><p className="mt-1 text-xs text-slate-400">Where your attention is needed</p><div className="mt-4">{priority.isPending ? <Skeleton className="h-64" /> : priority.isError ? <ErrorState error={priority.error} retry={() => { void priority.refetch() }} /> : <Suspense fallback={<Skeleton className="h-64" />}><DistributionChart kind="bar" label="Task counts by priority; exact counts are listed below" items={priority.data.map((item, i) => ({ name: priorityLabels[item.priority], count: item.count, color: priorityColors[i % priorityColors.length] }))} /></Suspense>}</div></Card></div>
    <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1.8fr)_minmax(0,1fr)]"><Card><div className="mb-5 flex items-center justify-between gap-3"><h2 className="section-title">Recent tasks</h2><Link className="inline-flex min-h-11 items-center gap-1 text-xs text-indigo-600 hover:underline" to="/tasks">All tasks<ArrowRight size={13} /></Link></div>{recent.isPending ? <Skeleton className="h-56" /> : recent.isError ? <ErrorState error={recent.error} retry={() => { void recent.refetch() }} /> : recent.data.items.length ? <TaskTable tasks={recent.data.items} /> : <EmptyState title="A fresh start" description="Your next idea, project, or small win starts with a task." action={<Button variant="secondary" onClick={() => setCreate(true)}><Plus size={15} />Create your first task</Button>} />}</Card>
      <Card><div className="flex items-center justify-between gap-3"><h2 className="section-title">Recent activity</h2><Link className="inline-flex min-h-11 items-center text-xs text-indigo-600 hover:underline" to="/activities">View all</Link></div>{activities.isPending ? <Skeleton className="mt-4 h-56" /> : activities.isError ? <ErrorState error={activities.error} retry={() => { void activities.refetch() }} /> : <ActivityFeed items={activities.data} compact />}</Card></div>
    <div className="grid gap-6 lg:grid-cols-2"><Card><h2 className="section-title">Needs attention</h2><p className="mt-1 text-xs text-slate-400">Your earliest overdue tasks</p>{overdue.isPending ? <Skeleton className="mt-5 h-32" /> : overdue.isError ? <ErrorState error={overdue.error} retry={() => { void overdue.refetch() }} /> : overdue.data.items.length ? <><ul className="mt-4 divide-y divide-slate-100">{overdue.data.items.map(task => <li key={task.id}><Link to={`/tasks/${task.id}`} className="flex min-h-11 items-center justify-between gap-3 py-3 text-sm text-slate-700 hover:text-indigo-600"><span className="break-words">{task.title}</span><ArrowRight size={15} className="shrink-0" /></Link></li>)}</ul><Link to="/overdue" className="mt-3 inline-flex min-h-11 items-center text-xs text-indigo-600 hover:underline">View all {overdue.data.total} overdue tasks →</Link></> : <EmptyState title="No overdue tasks" description="Your deadlines are looking clear." />}</Card>
      <Card><h2 className="section-title">Completion overview</h2><p className="mt-1 text-xs text-slate-400">Completed tasks as a share of all your tasks</p>{summary.data ? <><p className="metric-value mt-7">{summary.data.completion_rate}%</p><div className="mt-5"><Progress value={summary.data.completion_rate} /></div><p className="mt-5 text-xs leading-6 text-slate-500">{summary.data.completed_tasks} completed out of {summary.data.total_tasks} tasks. Cancelled tasks are included in the total.</p><Link className="mt-5 inline-flex min-h-11 items-center text-xs text-indigo-600 hover:underline" to="/blockers">Review outstanding blockers →</Link></> : summary.isError ? <ErrorState error={summary.error} /> : <Skeleton className="mt-5 h-32" />}</Card></div>
    <TaskEditor key={create ? 'create' : 'closed'} open={create} onClose={() => setCreate(false)} /></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\dashboard\OverduePage.tsx

````
import { useSearchParams } from 'react-router-dom'
import { dashboardApi } from '../../api/dashboard.api'
import { useApiQuery } from '../../hooks/useApiQuery'
import { Card, PageHeading, Pagination } from '../../components/ui/Surface'
import { EmptyState, ErrorState, PageSkeleton } from '../../components/ui/States'
import { TaskTable } from '../tasks/TaskTable'

export default function OverduePage() {
  const [params, setParams] = useSearchParams()
  const rawPage = Number(params.get('page') ?? 1)
  const page = Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1
  const query = useApiQuery(['overdue', page, 20], signal => dashboardApi.overdue(page, 20, signal))
  return <div className="space-y-6"><PageHeading title="Overdue tasks" description="Tasks past their deadlines, earliest first. Completed and cancelled tasks are excluded." />
    {query.isPending ? <PageSkeleton /> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : <Card>{query.data.items.length ? <TaskTable tasks={query.data.items} /> : <EmptyState title="No overdue tasks on this page" description="Your tasks may have changed. Return to the first page or check your task list." />}<div className="mt-5 border-t border-slate-100 pt-5"><Pagination page={page} total={query.data.total} totalPages={query.data.total_pages} onChange={next => setParams({ page: String(next) })} /></div></Card>}</div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\tasks\queries.ts

````
import { useMutation } from '@tanstack/react-query'
import { tasksApi } from '../../api/tasks.api'
import { useApiQuery, useRefreshWorkspace } from '../../hooks/useApiQuery'
import { useToast } from '../../components/ui/toast-context'
import type { TaskInput, TaskQuery } from '../../types/api'

export function useTasks(params: TaskQuery) { return useApiQuery(['tasks', params], signal => tasksApi.list(params, signal)) }
export function useTask(id: number | null) { return useApiQuery(['task', id], signal => tasksApi.detail(id!, signal), id !== null) }
export function useTaskActions() {
  const refresh = useRefreshWorkspace()
  const notify = useToast()
  const create = useMutation({ mutationFn: tasksApi.create, onSuccess: async () => { notify('Task created.'); await refresh() } })
  const update = useMutation({ mutationFn: ({ id, body }: { id: number; body: Partial<TaskInput> }) => tasksApi.update(id, body), onSuccess: async () => { notify('Task updated.'); await refresh() } })
  const remove = useMutation({ mutationFn: tasksApi.remove, onSuccess: async (_result, id) => { notify('Task deleted.'); await refresh(id) } })
  return { create, update, remove }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\tasks\task-form.ts

````
import { z } from 'zod'
import { prioritySchema, statusSchema } from '../../types/api'
import type { TaskInput } from '../../types/api'

export const taskFormSchema = z.object({
  title: z.string().trim().min(1, 'Enter a title.').max(150, 'Use 150 characters or fewer.'),
  description: z.string().max(20000, 'Use 20,000 characters or fewer.'),
  status: statusSchema, priority: prioritySchema,
  progress_percentage: z.number({ error: 'Enter a number.' }).int('Use a whole number.').min(0).max(100),
  due_date: z.string().refine(value => !value || !Number.isNaN(new Date(value).getTime()), 'Enter a valid date and time.'),
})
export type TaskFormValues = z.infer<typeof taskFormSchema>
export function taskPayload(values: TaskFormValues): TaskInput {
  return { ...values, description: values.description.trim() || null, due_date: values.due_date ? new Date(values.due_date).toISOString() : null }
}

export function taskPatch(values: TaskFormValues, dirty: Partial<Record<keyof TaskFormValues, boolean>>): Partial<TaskInput> {
  const body = taskPayload(values)
  return {
    ...(dirty.title ? { title: body.title } : {}),
    ...(dirty.description ? { description: body.description } : {}),
    ...(dirty.status ? { status: body.status } : {}),
    ...(dirty.priority ? { priority: body.priority } : {}),
    ...(dirty.progress_percentage ? { progress_percentage: body.progress_percentage } : {}),
    ...(dirty.due_date ? { due_date: body.due_date } : {}),
  }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\tasks\TaskBadges.tsx

````
import type { TaskPriority, TaskStatus } from '../../types/api'
import { priorityLabels, statusLabels } from '../../lib/format'

const statusColors: Record<TaskStatus, string> = { TODO: 'bg-slate-100 text-slate-600', IN_PROGRESS: 'bg-blue-50 text-blue-700', BLOCKED: 'bg-amber-50 text-amber-800', COMPLETED: 'bg-emerald-50 text-emerald-700', CANCELLED: 'bg-slate-100 text-slate-500' }
const priorityColors: Record<TaskPriority, string> = { LOW: 'bg-slate-100 text-slate-600', MEDIUM: 'bg-indigo-50 text-indigo-700', HIGH: 'bg-orange-50 text-orange-700', URGENT: 'bg-red-50 text-red-700' }
export function StatusBadge({ status }: { status: TaskStatus }) { return <span className={`badge ${statusColors[status]}`}><span className="h-1.5 w-1.5 rounded-full bg-current" aria-hidden="true" />{statusLabels[status]}</span> }
export function PriorityBadge({ priority }: { priority: TaskPriority }) { return <span className={`badge ${priorityColors[priority]}`}>{priorityLabels[priority]}</span> }

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\tasks\TaskDetailPage.tsx

````
import { useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { ArrowLeft, Pencil, Trash2 } from 'lucide-react'
import { activitiesApi } from '../../api/activities.api'
import { useApiQuery } from '../../hooks/useApiQuery'
import { Card, Field, PageHeading, Progress } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'
import { ConfirmDialog } from '../../components/ui/Dialog'
import { ErrorState, PageSkeleton } from '../../components/ui/States'
import { dateTime, validId } from '../../lib/format'
import { useTask, useTaskActions } from './queries'
import { PriorityBadge, StatusBadge } from './TaskBadges'
import { TaskEditor } from './TaskEditor'
import { ActivityFeed } from '../activities/ActivityFeed'
import { BlockerPanel } from '../blockers/BlockerPanel'
import { InsightsUnavailable } from '../ai-insights/InsightsPage'
import NotFoundPage from '../../pages/NotFoundPage'

export default function TaskDetailPage() {
  const { taskId } = useParams()
  const id = validId(taskId)
  const navigate = useNavigate()
  const query = useTask(id)
  const [edit, setEdit] = useState(false)
  const [deleting, setDeleting] = useState(false)
  const [limit, setLimit] = useState(20)
  const history = useApiQuery(['task-activities', id, limit], signal => activitiesApi.task(id!, limit, signal), id !== null)
  const { remove } = useTaskActions()
  if (!id) return <NotFoundPage />
  if (query.isPending) return <PageSkeleton />
  if (query.isError) return <ErrorState error={query.error} retry={() => { void query.refetch() }} />
  const task = query.data
  return <div className="space-y-6"><Link className="mb-2 inline-flex min-h-11 items-center gap-2 text-xs text-slate-500 hover:text-indigo-600" to="/tasks"><ArrowLeft size={15} />Back to tasks</Link>
    <PageHeading eyebrow={`Task #${task.id}`} title={task.title} description={`Created ${dateTime(task.created_at)} · Updated ${dateTime(task.updated_at, true)}`} action={<><Button variant="secondary" onClick={() => setEdit(true)}><Pencil size={15} />Edit task</Button><Button variant="ghost" onClick={() => { remove.reset(); setDeleting(true) }}><Trash2 size={15} />Delete</Button></>} />
    <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1.6fr)_minmax(0,1fr)]"><div className="min-w-0 space-y-6"><Card><div className="mb-6 flex flex-wrap gap-2"><StatusBadge status={task.status} /><PriorityBadge priority={task.priority} /></div><h2 className="section-title">Description</h2><p className="mt-3 whitespace-pre-wrap break-words text-sm leading-7 text-slate-600">{task.description || 'No description added.'}</p>
      <div className="mt-7 border-t border-slate-100 pt-5"><h2 className="section-title mb-4">Progress</h2><Progress value={task.progress_percentage} /></div>
      <dl className="mt-6 grid gap-5 border-t border-slate-100 pt-5 sm:grid-cols-3">{[['Due date', task.due_date], ['Started', task.started_at], ['Completed', task.completed_at]].map(([label, value]) => <div key={label}><dt className="text-xs text-slate-400">{label}</dt><dd className="mt-2 text-sm text-slate-700">{value ? dateTime(value, true) : 'Not set'}</dd></div>)}</dl></Card>
      <Card><div className="mb-5 flex flex-wrap items-end justify-between gap-3"><h2 className="section-title">Task history</h2><Field label="Show latest" htmlFor="task-history-limit"><select id="task-history-limit" className="input" value={limit} onChange={e => setLimit(Number(e.target.value))}><option value={20}>20 updates</option><option value={50}>50 updates</option><option value={100}>100 updates</option></select></Field></div>{history.isPending ? <PageSkeleton /> : history.isError ? <ErrorState error={history.error} retry={() => { void history.refetch() }} /> : <ActivityFeed items={history.data} />}</Card></div>
      <div className="min-w-0 space-y-6"><Card><h2 className="section-title mb-4">Blockers</h2><BlockerPanel key={id} taskId={id} /></Card><Card><h2 className="section-title">AI insights</h2><InsightsUnavailable /></Card></div></div>
    <TaskEditor key={edit ? 'edit' : 'closed'} open={edit} onClose={() => setEdit(false)} task={task} />
    <ConfirmDialog open={deleting} title="Delete this task?" description="This permanently deletes the task and its blockers, activity history, and stored insights. This cannot be undone." busy={remove.isPending} onClose={() => { setDeleting(false); remove.reset() }} onConfirm={() => remove.mutate(id, { onSuccess: () => navigate('/tasks', { replace: true }) })} error={remove.error ? <ErrorState error={remove.error} /> : undefined} /></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\tasks\TaskEditor.tsx

````
import { useEffect } from 'react'
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { Dialog } from '../../components/ui/Dialog'
import { Button } from '../../components/ui/Button'
import { Field } from '../../components/ui/Surface'
import { ErrorState } from '../../components/ui/States'
import { statuses, priorities } from '../../types/api'
import type { Task } from '../../types/api'
import { localDateInput, priorityLabels, statusLabels } from '../../lib/format'
import { validationErrors } from '../../lib/errors'
import { useTaskActions } from './queries'
import { taskFormSchema, taskPayload, taskPatch } from './task-form'
import type { TaskFormValues } from './task-form'

export function TaskEditor({ open, onClose, task }: { open: boolean; onClose: () => void; task?: Task }) {
  const { create, update } = useTaskActions()
  const mutation = task ? update : create
  const { register, handleSubmit, reset, formState: { errors, isDirty, dirtyFields }, setError } = useForm<TaskFormValues>({ resolver: zodResolver(taskFormSchema) })
  useEffect(() => {
    if (open) reset({ title: task?.title ?? '', description: task?.description ?? '', status: task?.status ?? 'TODO', priority: task?.priority ?? 'MEDIUM', progress_percentage: task?.progress_percentage ?? 0, due_date: localDateInput(task?.due_date ?? null) })
  }, [open, task, reset])
  const submit = handleSubmit(async values => {
    try {
      const body = taskPayload(values)
      if (task) await update.mutateAsync({ id: task.id, body: taskPatch(values, dirtyFields) })
      else await create.mutateAsync(body)
      onClose()
    } catch (error) {
      for (const detail of validationErrors(error)) {
        if (detail.field in values) setError(detail.field as keyof TaskFormValues, { type: 'server', message: detail.message })
      }
    }
  })
  const close = () => { if (!mutation.isPending) { create.reset(); update.reset(); onClose() } }
  return <Dialog open={open} onClose={close} title={task ? 'Edit task' : 'Create a task'} description="A clear next step makes all the difference." busy={mutation.isPending}>
    <form onSubmit={submit} noValidate className="space-y-5"><fieldset disabled={mutation.isPending} className="min-w-0 space-y-5">
      <Field label="Title" htmlFor="task-title" error={errors.title?.message}><input id="task-title" className="input" autoComplete="off" maxLength={150} {...register('title')} aria-invalid={!!errors.title} aria-describedby={errors.title ? 'task-title-error' : undefined} placeholder="What needs to get done?" /></Field>
      <Field label="Description" htmlFor="task-description" error={errors.description?.message}><textarea id="task-description" className="input" rows={4} maxLength={20000} {...register('description')} aria-invalid={!!errors.description} aria-describedby={errors.description ? 'task-description-error' : undefined} placeholder="Add context, details, or a definition of done…" /></Field>
      <div className="grid gap-4 sm:grid-cols-2"><Field label="Status" htmlFor="task-status" error={errors.status?.message}><select id="task-status" className="input" {...register('status')}>{statuses.map(value => <option key={value} value={value}>{statusLabels[value]}</option>)}</select></Field>
        <Field label="Priority" htmlFor="task-priority" error={errors.priority?.message}><select id="task-priority" className="input" {...register('priority')}>{priorities.map(value => <option key={value} value={value}>{priorityLabels[value]}</option>)}</select></Field></div>
      <div className="grid gap-4 sm:grid-cols-2"><Field label="Progress (%)" htmlFor="task-progress" error={errors.progress_percentage?.message}><input id="task-progress" type="number" min={0} max={100} step={1} className="input" {...register('progress_percentage', { valueAsNumber: true })} aria-invalid={!!errors.progress_percentage} aria-describedby={errors.progress_percentage ? 'task-progress-error' : undefined} /></Field>
        <Field label="Due date" htmlFor="task-due" error={errors.due_date?.message} hint="Your local timezone; optional."><input id="task-due" type="datetime-local" className="input" {...register('due_date')} aria-describedby="task-due-hint" /></Field></div>
      <p className="text-xs leading-5 text-slate-500">Changing status to Completed sets progress to 100%; To do resets it to 0%. Editing progress alone can start, complete, or reopen a task.</p>
    </fieldset>{mutation.error && <ErrorState error={mutation.error} />}
      <div className="flex flex-wrap justify-end gap-3 border-t border-slate-100 pt-5"><Button variant="secondary" onClick={close} disabled={mutation.isPending}>Cancel</Button><Button type="submit" busy={mutation.isPending} disabled={!!task && !isDirty}>{task ? 'Save changes' : 'Create task'}</Button></div></form>
  </Dialog>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\tasks\TasksPage.tsx

````
import { useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Plus, Search, SlidersHorizontal } from 'lucide-react'
import { Button } from '../../components/ui/Button'
import { Card, Field, PageHeading, Pagination } from '../../components/ui/Surface'
import { EmptyState, ErrorState, PageSkeleton } from '../../components/ui/States'
import { priorities, prioritySchema, statuses, statusSchema } from '../../types/api'
import type { TaskQuery } from '../../types/api'
import { priorityLabels, statusLabels } from '../../lib/format'
import { useTasks } from './queries'
import { TaskEditor } from './TaskEditor'
import { TaskTable } from './TaskTable'

export default function TasksPage() {
  const [searchParams, setSearchParams] = useSearchParams()
  const [editorOpen, setEditorOpen] = useState(false)
  const search = searchParams.get('search')?.slice(0, 150) ?? ''
  const rawPage = Number(searchParams.get('page') ?? 1)
  const page = Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1
  const status = statusSchema.safeParse(searchParams.get('task_status'))
  const priority = prioritySchema.safeParse(searchParams.get('priority'))
  const rawSort = searchParams.get('sort_by')
  const sort: TaskQuery['sort_by'] = rawSort === 'due_date' || rawSort === 'title' || rawSort === 'priority' || rawSort === 'status' ? rawSort : 'created_at'
  const order = searchParams.get('sort_order') === 'asc' ? 'asc' : 'desc'
  const params: TaskQuery = { search: search || undefined, task_status: status.success ? status.data : undefined, priority: priority.success ? priority.data : undefined, page, page_size: 20, sort_by: sort, sort_order: order }
  const query = useTasks(params)
  const setFilter = (key: string, value: string) => { setSearchParams(previous => { const next = new URLSearchParams(previous); if (value) next.set(key, value); else next.delete(key); if (key !== 'page') next.delete('page'); return next }) }
  return <div className="space-y-6"><PageHeading eyebrow="Your next move" title="My tasks" description="Keep your priorities organized and your progress in view." action={<Button onClick={() => setEditorOpen(true)}><Plus size={17} />Create task</Button>} />
    <Card><form className="flex flex-wrap items-end gap-4" onSubmit={e => { e.preventDefault(); const data = new FormData(e.currentTarget); setFilter('search', String(data.get('search') ?? '').trim()) }}>
      <div className="min-w-0 flex-1 basis-52"><Field label="Search tasks" htmlFor="task-search"><div className="flex gap-2"><input key={search} id="task-search" name="search" className="input" defaultValue={search} maxLength={150} placeholder="Search title or description…" /><Button variant="secondary" type="submit" aria-label="Search tasks"><Search size={18} /></Button></div></Field></div>
      <Field label="Status" htmlFor="filter-status"><select id="filter-status" className="input" value={params.task_status ?? ''} onChange={e => setFilter('task_status', e.target.value)}><option value="">All statuses</option>{statuses.map(item => <option key={item} value={item}>{statusLabels[item]}</option>)}</select></Field>
      <Field label="Priority" htmlFor="filter-priority"><select id="filter-priority" className="input" value={params.priority ?? ''} onChange={e => setFilter('priority', e.target.value)}><option value="">All priorities</option>{priorities.map(item => <option key={item} value={item}>{priorityLabels[item]}</option>)}</select></Field>
      <Field label="Sort by" htmlFor="filter-sort"><select id="filter-sort" className="input" value={sort} onChange={e => setFilter('sort_by', e.target.value)}><option value="created_at">Created date</option><option value="due_date">Due date</option><option value="title">Title</option><option value="priority">Priority</option><option value="status">Status</option></select></Field>
      <Field label="Order" htmlFor="filter-order"><select id="filter-order" className="input" value={order} onChange={e => setFilter('sort_order', e.target.value)}><option value="desc">Descending</option><option value="asc">Ascending</option></select></Field>
      {searchParams.size > 0 && <Button variant="ghost" onClick={() => setSearchParams({})}><SlidersHorizontal size={16} />Reset</Button>}</form></Card>
    {query.isPending ? <PageSkeleton /> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : <Card>
      <div className="mb-5 flex items-center justify-between gap-2"><h2 className="section-title">All tasks <span className="ml-2 font-normal text-slate-400">{query.data.total}</span></h2>{query.isFetching && <span className="text-xs text-slate-400" role="status">Refreshing…</span>}</div>
      {query.data.items.length ? <TaskTable tasks={query.data.items} /> : <EmptyState title={query.data.total ? 'No tasks on this page' : searchParams.size ? 'No matching tasks' : 'No tasks yet'} description={searchParams.size ? 'Try changing your filters or returning to the first page.' : 'Create your first task to start making progress.'} action={<Button variant="secondary" onClick={() => query.data.total ? setFilter('page', '1') : searchParams.size ? setSearchParams({}) : setEditorOpen(true)}>{query.data.total ? 'Go to first page' : searchParams.size ? 'Clear filters' : 'Create task'}</Button>} />}
      <div className="mt-5 border-t border-slate-100 pt-5"><Pagination page={page} total={query.data.total} totalPages={query.data.total_pages} onChange={next => setFilter('page', String(next))} busy={query.isFetching} /></div></Card>}
    <TaskEditor key={editorOpen ? 'open' : 'closed'} open={editorOpen} onClose={() => setEditorOpen(false)} /></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\features\tasks\TaskTable.tsx

````
import { Link } from 'react-router-dom'
import { ArrowUpRight } from 'lucide-react'
import type { Task } from '../../types/api'
import { dateTime } from '../../lib/format'
import { Progress } from '../../components/ui/Surface'
import { PriorityBadge, StatusBadge } from './TaskBadges'

export function TaskTable({ tasks }: { tasks: Task[] }) {
  return <><div className="space-y-3 sm:hidden">{tasks.map(task => <article key={task.id} className="rounded-lg border border-slate-200 p-4"><Link to={`/tasks/${task.id}`} className="block break-words text-sm font-semibold text-slate-800 hover:text-indigo-600">{task.title}</Link>
    <div className="my-3 flex flex-wrap gap-2"><StatusBadge status={task.status} /><PriorityBadge priority={task.priority} /></div><Progress value={task.progress_percentage} /><p className="mt-3 text-xs text-slate-500">{task.due_date ? `Due ${dateTime(task.due_date)}` : 'No due date'}</p></article>)}</div>
    <div className="table-scroll hidden sm:block"><table className="data-table"><caption className="sr-only">Tasks with status, priority, progress, and due date</caption><thead><tr><th scope="col">Task</th><th scope="col">Status</th><th scope="col">Priority</th><th scope="col">Progress</th><th scope="col">Due date</th><th scope="col"><span className="sr-only">Open task</span></th></tr></thead>
      <tbody>{tasks.map(task => <tr key={task.id} className="hover:bg-slate-50/60"><td className="min-w-44 max-w-80"><Link to={`/tasks/${task.id}`} className="block break-words font-medium text-slate-800 hover:text-indigo-600">{task.title}</Link><p className="mt-1 text-[11px] text-slate-400">#{task.id}</p></td>
        <td><StatusBadge status={task.status} /></td><td><PriorityBadge priority={task.priority} /></td><td><Progress value={task.progress_percentage} /></td><td className="whitespace-nowrap text-xs text-slate-500">{dateTime(task.due_date)}</td><td><Link to={`/tasks/${task.id}`} className="flex h-11 w-11 items-center justify-center rounded-lg text-slate-400 hover:bg-indigo-50 hover:text-indigo-600" aria-label={`Open task: ${task.title}`}><ArrowUpRight size={17} /></Link></td></tr>)}</tbody></table></div></>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\hooks\useApiQuery.ts

````
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { useAuth } from '../features/auth/useAuth'

export function useApiQuery<T>(key: readonly unknown[], load: (signal: AbortSignal) => Promise<T>, enabled = true) {
  const { user } = useAuth()
  return useQuery({ queryKey: ['workspace', user?.id, ...key], queryFn: ({ signal }) => load(signal), enabled: !!user && enabled })
}

export function useRefreshWorkspace() {
  const client = useQueryClient()
  const { user } = useAuth()
  return async (deletedTaskId?: number) => {
    // Leave the removed task visible until navigation; never refetch a just-deleted resource.
    if (deletedTaskId !== undefined) {
      await client.invalidateQueries({ queryKey: ['workspace', user?.id], refetchType: 'none', predicate: query =>
        ['task', 'blockers', 'task-activities'].includes(String(query.queryKey[2])) && query.queryKey[3] === deletedTaskId })
    }
    await client.invalidateQueries({ queryKey: ['workspace', user?.id], predicate: query =>
      deletedTaskId === undefined || !(['task', 'blockers', 'task-activities'].includes(String(query.queryKey[2])) && query.queryKey[3] === deletedTaskId) })
  }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\lib\errors.ts

````
import { isAxiosError } from 'axios'

export function errorMessage(error: unknown): string {
  if (isAxiosError(error)) {
    const message: unknown = error.response?.data?.error?.message
    if (typeof message === 'string') return message
    if (error.code === 'ECONNABORTED') return 'The server took too long to respond. Please try again.'
    if (!error.response) return 'Cannot reach the server. Check your connection and try again.'
    return `The request failed (${error.response.status}). Please try again.`
  }
  return error instanceof Error ? error.message : 'An unexpected error occurred. Please try again.'
}

export function requestId(error: unknown): string | undefined {
  if (!isAxiosError(error)) return undefined
  const id: unknown = error.response?.headers['x-request-id']
  return typeof id === 'string' ? id : undefined
}

export function validationErrors(error: unknown): { field: string; message: string }[] {
  if (!isAxiosError(error)) return []
  const details: unknown = error.response?.data?.error?.details
  if (!Array.isArray(details)) return []
  return details.flatMap((item: unknown) => {
    if (!item || typeof item !== 'object' || !('loc' in item) || !('msg' in item)) return []
    if (!Array.isArray(item.loc) || typeof item.msg !== 'string') return []
    const field = item.loc.at(-1)
    return typeof field === 'string' ? [{ field, message: item.msg }] : []
  })
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\lib\format.ts

````
import type { TaskPriority, TaskStatus } from '../types/api'

export const statusLabels: Record<TaskStatus, string> = { TODO: 'To do', IN_PROGRESS: 'In progress', BLOCKED: 'Blocked', COMPLETED: 'Completed', CANCELLED: 'Cancelled' }
export const priorityLabels: Record<TaskPriority, string> = { LOW: 'Low', MEDIUM: 'Medium', HIGH: 'High', URGENT: 'Urgent' }
function apiDate(value: string) {
  // PostgreSQL returns offsets. Treat a legacy timezone-less API timestamp as UTC.
  return new Date(/(?:Z|[+-]\d{2}:\d{2})$/i.test(value) ? value : `${value}Z`)
}
export function dateTime(value: string | null, withTime = false) {
  if (!value) return 'No due date'
  const date = apiDate(value)
  if (Number.isNaN(date.getTime())) return 'Date unavailable'
  return new Intl.DateTimeFormat(undefined, { dateStyle: 'medium', ...(withTime ? { timeStyle: 'short' as const } : {}) }).format(date)
}
export function localDateInput(value: string | null) {
  if (!value) return ''
  const date = apiDate(value)
  if (Number.isNaN(date.getTime())) return ''
  const local = new Date(date.getTime() - date.getTimezoneOffset() * 60000)
  return local.toISOString().slice(0, 16)
}
export function validId(value: string | undefined): number | null {
  if (!value || !/^\d+$/.test(value)) return null
  const id = Number(value)
  return Number.isSafeInteger(id) && id > 0 ? id : null
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\lib\query-client.ts

````
import { QueryClient } from '@tanstack/react-query'
import { isAxiosError } from 'axios'

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 30_000,
      retry: (failureCount, error) => {
        if (isAxiosError(error) && error.response && error.response.status < 500) {
          return false
        }
        return failureCount < 2
      },
    },
    mutations: { retry: false },
  },
})

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\pages\NotFoundPage.tsx

````
import { Link } from 'react-router-dom'
import { EmptyState } from '../components/ui/States'
import { Card, PageHeading } from '../components/ui/Surface'

export default function NotFoundPage() {
  return <div><PageHeading title="Page not found" description="This page may have moved, or the address may be incorrect." /><Card><EmptyState title="Let’s get you back on track" description="Your tasks and workspace are still available from the overview." action={<Link to="/" className="btn btn-primary">Back to overview</Link>} /></Card></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\pages\UiPreviewPage.tsx

````
import { useState } from 'react'
import { Button } from '../components/ui/Button'
import { ConfirmDialog } from '../components/ui/Dialog'
import { Card, Field, PageHeading, Pagination, Progress } from '../components/ui/Surface'
import { EmptyState, ErrorState, Skeleton } from '../components/ui/States'
import { useToast } from '../components/ui/toast-context'

// Development-only component gallery. No backend data or simulated product metrics.
export default function UiPreviewPage() {
  const [confirm, setConfirm] = useState(false)
  const [page, setPage] = useState(1)
  const notify = useToast()
  return <div className="space-y-6"><PageHeading eyebrow="Development only" title="Interface preview" description="Shared controls, feedback states, and responsive layout checks." />
    <div className="grid gap-5 md:grid-cols-2"><Card><h2 className="section-title">Controls</h2><div className="mt-5 flex flex-wrap gap-3"><Button onClick={() => notify('Preview notification displayed.')}>Show notification</Button>
      <Button variant="secondary" onClick={() => setConfirm(true)}>Open confirmation</Button><Button disabled>Disabled</Button><Button busy>Saving</Button></div>
      <div className="mt-6"><Field label="Example input" htmlFor="example-input" hint="A reusable labeled input."><input id="example-input" className="input" placeholder="Enter a value" /></Field></div><div className="mt-6"><Progress value={50} /></div></Card>
      <Card><h2 className="section-title">Loading state</h2><div role="status" aria-label="Loading preview" className="mt-5 space-y-4"><Skeleton className="h-6 w-1/2" /><Skeleton className="h-20" /></div></Card>
      <Card><EmptyState title="Nothing here yet" description="Empty states explain the next available step." /></Card>
      <Card><ErrorState error={new Error('Example error state for interface verification.')} retry={() => notify('Retry action received.')} /></Card></div>
    <Card><Pagination page={page} totalPages={3} total={30} onChange={setPage} /></Card>
    <ConfirmDialog open={confirm} onClose={() => setConfirm(false)} title="Preview confirmation" description="This preview does not delete any records." onConfirm={() => { setConfirm(false); notify('Preview confirmed. No records were changed.') }} /></div>
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\types\api.ts

````
import { z } from 'zod'

export const statuses = ['TODO', 'IN_PROGRESS', 'BLOCKED', 'COMPLETED', 'CANCELLED'] as const
export const priorities = ['LOW', 'MEDIUM', 'HIGH', 'URGENT'] as const
export const statusSchema = z.enum(statuses)
export const prioritySchema = z.enum(priorities)
const id = z.number().int().positive().max(Number.MAX_SAFE_INTEGER)
const datetime = z.string()
export const userSchema = z.object({ id, email: z.string(), full_name: z.string(), profile_picture: z.string().nullable(), is_active: z.boolean() })
export const tokenSchema = z.object({ access_token: z.string().min(1), token_type: z.string(), user: userSchema })
export const taskSchema = z.object({
  id, title: z.string(), description: z.string().nullable(), status: statusSchema, priority: prioritySchema,
  progress_percentage: z.number().int().min(0).max(100), due_date: datetime.nullable(), started_at: datetime.nullable(),
  completed_at: datetime.nullable(), created_at: datetime, updated_at: datetime,
})
export const taskPageSchema = z.object({ items: z.array(taskSchema), total: z.number().int().nonnegative(), page: z.number().int().positive(), page_size: z.number().int().positive(), total_pages: z.number().int().nonnegative() })
export const blockerSchema = z.object({ id, task_id: id, description: z.string(), is_resolved: z.boolean(), created_at: datetime, resolved_at: datetime.nullable() })
export const activitySchema = z.object({ id, task_id: id, activity_type: z.string(), old_value: z.string().nullable(), new_value: z.string().nullable(), description: z.string().nullable(), created_at: datetime })
export const summarySchema = z.object({
  total_tasks: z.number(), todo_tasks: z.number(), in_progress_tasks: z.number(), blocked_tasks: z.number(), completed_tasks: z.number(),
  cancelled_tasks: z.number(), overdue_tasks: z.number(), unresolved_blockers: z.number(), completion_rate: z.number(), average_progress: z.number(),
})
export const statusBreakdownSchema = z.array(z.object({ status: statusSchema, count: z.number().int().nonnegative() }))
export const priorityBreakdownSchema = z.array(z.object({ priority: prioritySchema, count: z.number().int().nonnegative() }))
export type User = z.infer<typeof userSchema>
export type Task = z.infer<typeof taskSchema>
export type TaskPage = z.infer<typeof taskPageSchema>
export type Blocker = z.infer<typeof blockerSchema>
export type Activity = z.infer<typeof activitySchema>
export type Summary = z.infer<typeof summarySchema>
export type TaskStatus = z.infer<typeof statusSchema>
export type TaskPriority = z.infer<typeof prioritySchema>
export type TaskInput = Pick<Task, 'title' | 'description' | 'status' | 'priority' | 'progress_percentage' | 'due_date'>
export type TaskQuery = {
  search?: string; task_status?: TaskStatus; priority?: TaskPriority; page?: number; page_size?: number;
  sort_by?: 'created_at' | 'due_date' | 'title' | 'priority' | 'status'; sort_order?: 'asc' | 'desc';
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\scripts\verify-react.mjs

````
import assert from 'node:assert/strict'
import { createRequire } from 'node:module'
import { dirname, isAbsolute, relative } from 'node:path'
import { fileURLToPath } from 'node:url'

const projectRoot = dirname(fileURLToPath(new URL('../package.json', import.meta.url)))
const requireFromProject = createRequire(new URL('../package.json', import.meta.url))
const appReact = requireFromProject('react')

for (const name of [
  'react-dom', 'react-router-dom', 'lucide-react',
  '@tanstack/react-query', 'react-hook-form', 'recharts',
]) {
  const dependencyPath = requireFromProject.resolve(name)
  const relativePath = relative(projectRoot, dependencyPath)
  assert.ok(!relativePath.startsWith('..') && !isAbsolute(relativePath),
    `${name} resolves outside the actual Vite project: ${dependencyPath}`)
  const requireFromDependency = createRequire(dependencyPath)
  assert.equal(requireFromDependency('react'), appReact,
    `${name} uses a different React instance from the app renderer`)
  console.log(`${name}: local dependency, shared React instance`)
}

assert.equal(requireFromProject('react/package.json').version,
  requireFromProject('react-dom/package.json').version,
  'React and React DOM versions must match')
console.log('React dependency checks passed.')

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tests\integration.mjs

````
import assert from 'node:assert/strict'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { fileURLToPath } from 'node:url'
import { resolve } from 'node:path'
import { createServer } from 'vite'

const root = fileURLToPath(new URL('../', import.meta.url))
const port = 18761
const base = `http://127.0.0.1:${port}`
const python = process.env.BACKEND_PYTHON || resolve(root, '../../.venv/Scripts/python.exe')
const child = spawn(python, ['-B', resolve(root, 'tests/isolated_api.py'), String(port)], {
  cwd: resolve(root, 'tests'), stdio: ['ignore', 'ignore', 'pipe'], windowsHide: true,
  env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' },
})
let backendError = ''
let spawnError
child.stderr.on('data', data => { backendError += data.toString().slice(-2000) })
child.on('error', error => { spawnError = error })
let vite
let count = 0
const check = (name, run) => async () => { await run(); console.log(`PASS ${++count}: ${name}`) }

try {
  let ready = false
  for (let attempt = 0; attempt < 80; attempt++) {
    if (spawnError) throw new Error(`Could not start backend Python: ${spawnError.message}`)
    if (child.exitCode !== null) throw new Error(`Isolated backend failed: ${backendError}`)
    try {
      const response = await fetch(`${base}/__isolated_test_marker`)
      const marker = await response.json()
      assert.equal(marker.isolated, true)
      assert.equal(marker.storage, 'sqlite-temporary')
      ready = true
      break
    } catch { await new Promise(resolve => setTimeout(resolve, 100)) }
  }
  assert.ok(ready, 'Isolated backend did not start; check BACKEND_PYTHON.')
  vite = await createServer({ root, cacheDir: 'node_modules/.vite-integration', server: { middlewareMode: true }, appType: 'custom' })
  const load = path => vite.ssrLoadModule(`/src/${path}`)
  const { api } = await load('api/axios.ts')
  api.defaults.baseURL = `${base}/api/v1`
  const { authApi } = await load('api/auth.api.ts')
  const { tasksApi } = await load('api/tasks.api.ts')
  const { blockersApi } = await load('api/blockers.api.ts')
  const { activitiesApi } = await load('api/activities.api.ts')
  const { dashboardApi } = await load('api/dashboard.api.ts')
  const { session, tokenExpiresAt } = await load('features/auth/session.ts')
  const { taskFormSchema, taskPayload, taskPatch } = await load('features/tasks/task-form.ts')
  const { blockerFormSchema } = await load('features/blockers/blocker-form.ts')
  const { errorMessage, validationErrors } = await load('lib/errors.ts')
  const { localDateInput } = await load('lib/format.ts')
  const { queryClient } = await load('lib/query-client.ts')
  const signIn = async credential => {
    const response = await authApi.login(credential)
    const generation = session.begin()
    session.setToken(response.access_token, generation)
    const user = await authApi.me()
    session.complete(user, generation)
    return response
  }
  const expectStatus = async (request, status) => {
    try { await request; assert.fail(`Expected HTTP ${status}`) }
    catch (error) { assert.equal(error.response?.status, status) }
  }
  await check('unauthenticated requests return 401', async () => { await expectStatus(authApi.me(), 401) })()
  let firstLogin
  await check('credential exchange, JWT header, current-user retrieval', async () => {
    firstLogin = await signIn('isolated-user-one')
    assert.equal(session.getSnapshot().user.email, 'isolated-user-one@example.invalid')
    assert.ok(tokenExpiresAt(firstLogin.access_token) > Date.now())
  })()
  const input = { title: 'Integration task Alpha', description: 'A literal 100% search', status: 'IN_PROGRESS', priority: 'HIGH', progress_percentage: 30, due_date: '2020-01-01T12:00:00.000Z' }
  let task
  await check('task creation and detail response decoding', async () => {
    task = await tasksApi.create(input)
    assert.equal(task.progress_percentage, 30)
    assert.equal((await tasksApi.detail(task.id)).title, input.title)
  })()
  await check('search, status, priority, sorting, pagination', async () => {
    await tasksApi.create({ ...input, title: 'Beta', status: 'TODO', due_date: null })
    const filtered = await tasksApi.list({ search: 'Alpha', task_status: 'IN_PROGRESS', priority: 'HIGH' })
    assert.equal(filtered.total, 1)
    assert.equal((await tasksApi.list({ search: '%' })).total, 2)
    const page = await tasksApi.list({ page: 2, page_size: 1, sort_by: 'title', sort_order: 'asc' })
    assert.equal(page.total_pages, 2)
    assert.equal(page.items[0].title, input.title)
  })()
  await check('task updates, nullable clearing, backend progress normalization', async () => {
    const done = await tasksApi.update(task.id, { status: 'COMPLETED', progress_percentage: 20 })
    assert.equal(done.progress_percentage, 100)
    assert.ok(done.completed_at)
    const reopened = await tasksApi.update(task.id, { progress_percentage: 35, description: null, due_date: null })
    assert.equal(reopened.status, 'IN_PROGRESS')
    assert.equal(reopened.description, null)
    assert.equal(reopened.due_date, null)
    await tasksApi.update(task.id, { due_date: input.due_date })
  })()
  let blocker
  await check('blocker create/list/resolve/reopen', async () => {
    blocker = await blockersApi.create(task.id, 'Waiting for an answer')
    assert.equal((await blockersApi.list(task.id)).length, 1)
    assert.equal((await blockersApi.resolve(task.id, blocker.id, true)).is_resolved, true)
    assert.equal((await blockersApi.resolve(task.id, blocker.id, false)).resolved_at, null)
  })()
  await check('dashboard aggregates and status/priority distributions', async () => {
    const summary = await dashboardApi.summary()
    assert.equal(summary.total_tasks, 2)
    assert.equal(summary.overdue_tasks, 1)
    assert.equal(summary.unresolved_blockers, 1)
    assert.equal((await dashboardApi.statuses()).reduce((sum, row) => sum + row.count, 0), 2)
    assert.equal((await dashboardApi.priorities()).reduce((sum, row) => sum + row.count, 0), 2)
    assert.equal((await dashboardApi.overdue()).items[0].id, task.id)
  })()
  await check('task and workspace activity metadata', async () => {
    const activity = await activitiesApi.task(task.id, 100)
    assert.ok(activity.some(item => item.activity_type === 'BLOCKER_REOPENED'))
    assert.ok(activity.some(item => item.activity_type === 'TASK_CREATED'))
    assert.ok((await activitiesApi.recent(100)).length >= activity.length)
  })()
  await check('server validation maps to form fields and preserves session', async () => {
    try { await tasksApi.update(task.id, { title: '' }); assert.fail('Expected 422') }
    catch (error) { assert.equal(error.response?.status, 422); assert.equal(validationErrors(error)[0].field, 'title'); assert.equal(errorMessage(error), 'Request validation failed') }
    assert.ok(session.getSnapshot().user)
  })()
  await check('cross-user ownership prevents task/blocker access', async () => {
    session.clear()
    await signIn('isolated-user-two')
    assert.equal((await tasksApi.list()).total, 0)
    await expectStatus(tasksApi.detail(task.id), 404)
    await expectStatus(blockersApi.list(task.id), 404)
    session.clear()
    await signIn('isolated-user-one')
  })()
  await check('blocker/task delete returns 204 and cascades history', async () => {
    await blockersApi.remove(task.id, blocker.id)
    assert.equal((await blockersApi.list(task.id)).length, 0)
    await tasksApi.remove(task.id)
    await expectStatus(tasksApi.detail(task.id), 404)
    await expectStatus(activitiesApi.task(task.id), 404)
    assert.equal((await dashboardApi.summary()).total_tasks, 1)
  })()
  await check('Zod form boundaries and timezone-aware request conversion', async () => {
    const valid = { ...input, due_date: '2027-01-01T12:30', description: '' }
    assert.ok(taskFormSchema.safeParse(valid).success)
    for (const bad of [{ ...valid, title: '   ' }, { ...valid, progress_percentage: 101 }, { ...valid, progress_percentage: 1.5 }, { ...valid, due_date: 'invalid' }, { ...valid, description: 'x'.repeat(20001) }]) assert.equal(taskFormSchema.safeParse(bad).success, false)
    assert.equal(taskPayload({ ...valid, due_date: '' }).due_date, null)
    assert.match(taskPayload(valid).due_date, /Z$/)
    const timestamp = '2027-01-01T07:00:00'
    assert.equal(taskPayload({ ...valid, due_date: localDateInput(timestamp) }).due_date, `${timestamp}.000Z`)
    assert.equal(taskPayload({ ...valid, due_date: localDateInput(`${timestamp}Z`) }).due_date, `${timestamp}.000Z`)
    assert.deepEqual(taskPatch(valid, { progress_percentage: true }), { progress_percentage: 30 })
    assert.deepEqual(taskPatch({ ...valid, due_date: '', description: '' }, { due_date: true, description: true }), { due_date: null, description: null })
    assert.equal(blockerFormSchema.safeParse({ description: '   ' }).success, false)
    assert.equal(blockerFormSchema.safeParse({ description: 'x'.repeat(2001) }).success, false)
  })()
  await check('concurrent dashboard reads and task writes keep committed data', async () => {
    const before = (await dashboardApi.summary()).total_tasks
    await Promise.all([
      ...Array.from({ length: 5 }, (_, index) => tasksApi.create({ ...input, title: `Concurrent ${index}`, due_date: null })),
      ...Array.from({ length: 10 }, () => dashboardApi.summary()),
      ...Array.from({ length: 5 }, () => activitiesApi.recent()),
    ])
    assert.equal((await dashboardApi.summary()).total_tasks, before + 5)
  })()
  await check('401 clears token, authenticated user, and private Query cache', async () => {
    queryClient.setQueryData(['workspace', 1, 'private'], { title: 'Disposable test data' })
    const generation = session.begin()
    session.setToken('invalid-isolated-token', generation)
    await expectStatus(authApi.me(), 401)
    assert.equal(session.getToken(), null)
    assert.equal(session.getSnapshot().user, null)
    assert.equal(queryClient.getQueryCache().getAll().length, 0)
  })()
  session.clear()
  console.log(`\n${count} integration groups passed against the real FastAPI routes and SQLite. Google verification was stubbed only in the disposable test process.`)
} catch (error) {
  console.error(error instanceof Error ? error.message : 'Integration test failed.')
  process.exitCode = 1
} finally {
  if (vite) await vite.close()
  child.kill()
  if (child.exitCode === null) await Promise.race([once(child, 'exit'), new Promise(resolve => setTimeout(resolve, 3000))])
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tests\isolated_api.py

````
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
    if credential not in ("isolated-user-one", "isolated-user-two"):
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

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tests\ui-harness.mjs

````
// Browser verification harness, never included in the Vite production build.
// Uses the real application with the isolated FastAPI process on port 18762.
import { createElement, StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { QueryClientProvider } from '@tanstack/react-query'
import App from '../src/App.tsx'
import { api } from '../src/api/axios.ts'
import { authApi } from '../src/api/auth.api.ts'
import { session } from '../src/features/auth/session.ts'
import { queryClient } from '../src/lib/query-client.ts'
import '../src/index.css'

async function start() {
  if (!import.meta.env.DEV) throw new Error('Test harness is available only in development.')
  const base = 'http://127.0.0.1:18762'
  const marker = await (await fetch(`${base}/__isolated_test_marker`)).json()
  if (marker.isolated !== true || marker.storage !== 'sqlite-temporary') throw new Error('Refusing to test against a non-isolated backend.')
  api.defaults.baseURL = `${base}/api/v1`
  const response = await authApi.login('isolated-user-one')
  const generation = session.begin()
  session.setToken(response.access_token, generation)
  session.complete(await authApi.me(), generation)
  const requested = new URLSearchParams(window.location.search).get('path')
  const initialPath = requested?.startsWith('/') && !requested.startsWith('//') ? requested : '/'
  window.history.replaceState({}, '', initialPath)
  createRoot(document.getElementById('root')).render(createElement(StrictMode, null,
    createElement(QueryClientProvider, { client: queryClient }, createElement(App))))
}
start().catch(() => {
  document.getElementById('root').textContent = 'Isolated test server is unavailable. Start tests/isolated_api.py on port 18762. No production data was accessed.'
})

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tests\ui.html

````
<!doctype html>
<html lang="en">
  <head><meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" /><title>Isolated UI verification</title></head>
  <body><div id="root"></div><div style="position:fixed;bottom:0;left:0;z-index:100;background:#312e81;color:white;padding:4px 10px;font:10px system-ui;pointer-events:none">ISOLATED TEST WORKSPACE · temporary SQLite · no PostgreSQL data</div><script type="module" src="/tests/ui-harness.mjs"></script></body>
</html>

````
