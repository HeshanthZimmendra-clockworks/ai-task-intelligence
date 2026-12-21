# Frontend implementation report

Updated 2026-12-21. All frontend features supported by the inspected API are
implemented in the existing frontend/frontend Vite project. No backend source,
PostgreSQL data, migrations, or project directories were replaced or moved.

## Delivered behavior

| Area | Implementation |
| --- | --- |
| Layout | White sidebar at >=1024px, modal drawer below; sticky header, account link, responsive content/footer, keyboard skip link, route focus/scroll handling, Lucide branding/icons |
| Shared UI | Buttons with pending/disabled states, cards, headings, fields, progress, pagination, skeletons, errors/retry/request IDs, empty states, native modal/confirmation, dismissible notifications, error boundary |
| Authentication | Google Identity Services button, backend credential exchange, bearer interceptor, /auth/me verification, protected routes, intended-route return, in-memory JWT, token expiry/visibility checks, 401/403 rejection, query cancellation/cache clearing, logout |
| Reload handling | No bearer credential persists. A non-sensitive sessionStorage marker allows returning users a Google One Tap attempt; button remains available if browser/account consent is required. No nonexistent refresh route is called. |
| Dashboard | All ten supported metrics; real status/priority Recharts distributions; completion overview; recent tasks/activity; overdue tasks and a paginated overdue route. Independent errors/empty/loading states. |
| Tasks | Backend search/status/priority filters, sort column/order, URL state, pagination, validated create/edit, task detail, progress, timestamps, confirmed cascading deletion. Mutation responses use backend lifecycle rules. |
| Blockers | Paginated/searchable task selection, task-scoped listing/creation, resolve/reopen, resolution timestamp, confirmed deletion, activity and summary invalidation. No N+1 global blocker scan. |
| Activity | Workspace recent feed and task-specific history, limits 20/50/100, associated task link, type/time/description, expandable old/new values. No fictional history pagination. |
| AI insights | Dedicated route and task detail section honestly state unavailable. No invented recommendations or calls to nonexistent endpoints. |
| Account / routing | Actual user name/email/status; logout; task-ID validation; not-found page; document titles; lazy feature routes and a separate chart chunk |

## Source structure and responsibilities

All paths below are relative to
`D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend`.
Full current contents, including absolute paths, are in FRONTEND_FILES.md.

| Files / directory | Responsibility |
| --- | --- |
| src/App.tsx | Router, protected layout, lazy features, providers, route titles |
| src/main.tsx; src/lib/query-client.ts | StrictMode entry, Query provider, bounded query retries, no automatic mutation retry |
| src/types/api.ts | Exact API response schemas/types and enums; runtime decoding rejects incompatible responses |
| src/api/axios.ts; decode.ts | Central base/timeout/bearer headers, unauthorized handling, typed response validation |
| src/api/auth.api.ts | Google credential exchange and current user |
| src/api/tasks.api.ts | Task CRUD and query parameters |
| src/api/dashboard.api.ts | Summary, status/priority distributions, overdue pages |
| src/api/blockers.api.ts; activities.api.ts | Nested blocker operations and both activity feeds |
| src/hooks/useApiQuery.ts | User-scoped keys, AbortSignals, cache invalidation; deleted resources are not refetched during deletion navigation |
| src/lib/errors.ts; format.ts | Safe API/network errors, field errors/request IDs, labels, ID/date parsing, local datetime conversion |
| src/features/auth/* | Google SDK loader, responsive sign-in, in-memory session store, expiry provider, guard/layout, account |
| src/features/dashboard/* | Live overview and overdue list |
| src/features/tasks/* | Task list/table/badges, Zod form schema/payload, RHF editor, details, queries/mutations |
| src/features/blockers/* | Blocker Zod schema, scoped panel/form/mutations, task-selector page |
| src/features/activities/* | Feed with metadata and global recent-activity page |
| src/features/ai-insights/* | Explicit unavailable state and feature boundary |
| src/components/layout/* | Responsive shell/header/sidebar, shared brand and navigation |
| src/components/ui/* | Shared UI primitives, modal/confirmation, toast context/provider |
| src/components/common/ErrorBoundary.tsx | Recoverable page failure state; no user data/credential logging |
| src/components/charts/DistributionChart.tsx | Accessible count legends plus live Recharts donut/bar charts |
| src/pages/NotFoundPage.tsx | Route/resource address fallback |
| src/pages/UiPreviewPage.tsx | Development-only component gallery; no private data or auth bypass |
| src/index.css | Responsive layout, UI tokens/classes, focus and reduced-motion styles; Tailwind source scanning limited to src so documentation/test exports do not grow production CSS |
| index.html; public/task-intelligence.svg | Product metadata/title/theme and favicon |
| vite.config.ts; eslint.config.js; tsconfig*.json | React dedupe, Tailwind v4, fixed CORS-compatible dev port, strict compilation/lint |
| .env.example; .gitignore; .env | Public configuration template, env exclusions, ignored local API/public client-ID configuration; no backend secrets copied |
| tests/isolated_api.py | Real FastAPI application with test-only Google verifier and temporary SQLite; separate connections/WAL, disposable data |
| tests/integration.mjs | Repeatable frontend-adapter/contract/form/session integration checks; separate Vite cache so tests do not interfere with dev assets |
| tests/ui.html; ui-harness.mjs | Development-only browser harness using real application/components and isolated backend; visible test banner and marker guard |
| scripts/verify-react.mjs | Local dependency resolution and shared React instance regression check |
| package.json; package-lock.json; README.md | Dependencies, runnable checks, setup/testing/deployment instructions |

The original static src/pages/DashboardPage.tsx was replaced by the functional
feature implementation in src/features/dashboard/DashboardPage.tsx. Existing
unused template assets/App.css were left unreferenced rather than deleting user
files unnecessarily.

## Verification performed

### Build and dependency checks

- `npm run build`: strict TypeScript and Vite production build passed. Feature
  pages and Recharts are split into separate chunks; no large-chunk warning.
- `npm run lint`: passed with Hooks rules enabled.
- `npm run check:react`: React DOM, Router, Lucide, Query, RHF, and Recharts resolve
  inside the actual nested project and share the renderer's React instance.
- Original BrowserRouter and StrictMode remain. No React errors were suppressed.

### Real API implementation, isolated data

`npm run test:integration` passed 14 groups through actual frontend API adapters
and the actual FastAPI routers/services/repositories:

1. Anonymous /auth/me is rejected.
2. Credential exchange, JWT headers, current user, expiry extraction.
3. Task create/detail and exact response decoding.
4. Literal search, status/priority, sort, pagination.
5. Updates, nullable clearing, completion/progress normalization.
6. Blocker create/list/resolve/reopen.
7. Dashboard summary, counts, distributions, overdue selection.
8. Task/workspace activities and event metadata.
9. Validation errors map to fields without clearing a valid session.
10. Cross-user task/blocker access is denied.
11. Blocker/task deletion, 204 handling, cascading history removal.
12. Form length/progress/date constraints, PATCH omission versus nullable clearing,
    and UTC/local date round trips,
    including legacy timestamps lacking offsets.
13. Concurrent dashboard reads and task writes preserve committed data.
14. A 401 clears token, user, and private Query cache.

The server runs only on loopback in a disposable process. It never uses the
configured PostgreSQL connection. Its temporary SQLite database uses independent
connections and WAL; an earlier single-connection test-fixture race was found
and fixed before the successful browser workflows. Google verification is stubbed
only in this test process. No test credential is accepted by the real backend.

### Browser checks

- Shared shell/gallery verified at 1440×1000, 768×1024, and 390×844: no horizontal
  overflow, desktop sidebar/mobile drawer selection, keyboard focus, Escape return,
  body scroll locking/restoration, notifications, dialog and fallback UI.
- Real authenticated pages were exercised through the isolated harness. Dashboard
  metrics/charts updated from actual API writes. Empty create submission showed
  field validation; creating a task updated dashboard counts and recent activity.
- Task search/filter empty states and URL parameters were observed. Details,
  descriptions, progress, timestamps, task history, and unsupported-insight state
  rendered from real responses.
- Task editing reached COMPLETED/100%, then reopened IN_PROGRESS/60% through the
  actual form and backend normalization.
- Blocker form validation, creation, resolution, reopening, confirmation, and
  deletion worked; task activity updated accordingly.
- Task confirmation Cancel kept the task; confirming deletion returned to the
  task list and displayed the empty state/success notification.
- Global task-selector blocker page, activity limit selector, overdue, AI insights,
  account details, and logout to /login were exercised.
- At 390px, mobile task cards/details/edit dialog fit without document overflow;
  a 150-character unbroken title and 500-character unbroken description also fit.
- At 320px, the live sign-in page initially exposed a fixed Google button overflow.
  A ResizeObserver now resizes the button; after it settled, measured document
  width was 320px with no overflowing elements.
- Final checks also verified the authenticated dashboard/task-detail layouts at
  320px without overflow, unknown-route fallback/back navigation, and an unchanged
  due date of 2027-01-01T12:30 before/after editing another field. That fresh browser
  verification tab recorded no console warnings or errors.
- The normal application /tasks redirects anonymously to /login; the real Google
  button rendered using the configured public Web client ID.
- Existing dev server stopped during testing; a new Vite server was started and
  failed lazy-route loading was rechecked successfully with fresh dev assets.

### Live backend checks

Phase 1 verified real /health and /health/ready (HTTP 200), unauthorized /auth/me
and /dashboard/summary (401), CORS for localhost:5173, and exact agreement between
running OpenAPI and inspected source. Production PostgreSQL CRUD was not used as
test data. Existing model-relationship unittest passed.

## Remaining external checks / capability limits

- **Real Google account sign-in remains user-assisted verification.** Button
  rendering and isolated credential exchange are verified; consent, popup/FedCM,
  Google Console origin authorization, and a genuine credential exchange have not
  been completed using the user's account. Browser environments may decline One
  Tap; the button remains available. This is not represented as a passed Google
  OAuth end-to-end test.
- No AI generation/retrieval, historical trend analytics, blocker severity, or
  blocker description editing API exists. These cannot be completed exclusively
  in the frontend. No fabricated data or unnecessary backend endpoint was added.
- The pre-existing backend pytest suite still needs its environment reconciled
  (pytest missing; installed Starlette asks for httpx2 while requirements-dev.txt
  lists httpx). The new network integration suite does not depend on TestClient,
  pytest, or httpx2 and was run successfully.
- Stored backend openapi.json differs in route definitions from the running/source
  schema; docs/openapi.current.json is the inspected current contract.
- Production deployment must provide an SPA history fallback plus the configured
  Google/CORS origins. Deployment itself was not requested or performed.

## Commands and expected output

From the actual frontend root in PowerShell:

```powershell
npm run check:react
npm run lint
npm run build
npm run test:integration
npm run dev
```

Expected: shared React check passes; lint exits 0; build writes dist; 14 integration
groups pass; Vite serves localhost:5173. The dev server was left running for review.
See README.md for BACKEND_PYTHON and the optional disposable browser-test fixture.

Official API guidance used for Google callback/button/One Tap lifecycle:
[Google Identity Services JavaScript reference](https://developers.google.com/identity/gsi/web/reference/js-reference).
Query cancellation follows the [TanStack Query cancellation guide](https://tanstack.com/query/latest/docs/framework/react/guides/query-cancellation).
