# Phase record

Updated 2026-12-21. The frontend implementation now covers all capabilities exposed
by the inspected API. Phase 3 was verified and recorded before authentication work
began. Real Google-account verification and unavailable backend capabilities are
listed separately; they are not claimed as completed tests.

| Phase | Status | Evidence |
| --- | --- | --- |
| 1 Inspection | Complete | All routers/schemas/models/services/repositories/auth/CORS inspected; source and live OpenAPI agree; contract documented |
| 2 Foundation | Verified | Single local React instance, Router retained, strict TypeScript, Tailwind v4/Vite, lint, Axios/Query; build and browser startup pass |
| 3 Layout | Verified | Responsive shell/sidebar/drawer/header; reusable controls/states/dialogs/toasts; 1440×1000, 768×1024, 390×844 checks; keyboard focus/Escape/scroll lock and no overflow; recorded before Phase 4 |
| 4 Authentication | Implemented; isolated integration verified; real Google account check pending | GIS button, credential exchange, /auth/me, in-memory JWT, protected/intended routes, expiry/401/403/cache clearing, logout; real button renders; genuine Google consent/token exchange awaits user sign-in |
| 5 Dashboard | Implemented and verified with isolated real API | Ten supported metrics, status/priority charts, completion overview, recent tasks/activity, overdue list; metrics/charts update after actual fixture API writes |
| 6 Tasks | Implemented and verified with isolated real API/UI | Validated create/edit, details, progress, confirmed delete, search/filter/sort/page/URL state; normalization/nullable/date behavior tested |
| 7 Blockers / activities | Implemented and verified with isolated real API/UI | Searchable paginated task selector, blockers create/resolve/reopen/delete, task/global history and metadata, limits up to 100 |
| 8 AI insights | Frontend complete for available capability; backend unavailable | Honest unavailable state on insights/task pages; no generation/retrieval API, fabricated recommendations, or fake trends |
| 9 Integration | Frontend verification complete; external Google check pending | Strict build/lint/shared-React pass; 14 adapter/contract/form/session groups pass against real FastAPI + temporary SQLite; browser core workflows and responsive checks pass; PostgreSQL records preserved |

## Delivered architecture

- src/api: typed adapters and shared Axios/bearer/error handling.
- src/types: source-aligned API types with runtime Zod response validation.
- src/features: auth, dashboard, tasks, blockers, activities, AI insights.
- src/components: responsive layout, shared UI, charts, error boundary.
- src/hooks/useApiQuery.ts: user-scoped keys, AbortSignal support and invalidation.
- src/lib: date/ID/error/label helpers and Query client.
- tests: repeatable adapter integration tests and isolated browser harness.

The old static dashboard is replaced. Normal pages use real API calls, with no
mock data, synthetic metrics, or authentication bypass in the application. The
separate development-only test harness requires a disposable server marker and
is excluded from production output. No test account is created in PostgreSQL.

## Acceptance still requiring an external step

1. Sign in with the user's Google account at http://localhost:5173. Verify Google
   Console permits the exact origin and that the genuine credential exchange and
   personal workspace load. In-memory session reloads attempt Google One Tap for
   returning users but may need the sign-in button again; there is no refresh API.
2. Backend AI generation/retrieval and historical trend capabilities are absent.
   Blocker severity/description editing and a global blocker endpoint are also
   absent. Frontend states respect those limits.
3. The legacy backend pytest environment lacks pytest and the installed Starlette
   requests httpx2. No backend dependency changes were made. The new integration
   suite exercises real routes over HTTP and passes without those test libraries.
4. Production hosting needs SPA fallback plus production Google/CORS origins.

## Safety / verification record

No PostgreSQL reset, migration, ownership adoption, existing data write, backend
source edit, directory move, commit, or deployment was performed. Test operations
used disposable SQLite only. The local .env contains the API URL and the public
Google Web client ID; no database/JWT/client secrets were copied.

See IMPLEMENTATION_REPORT.md for exact checks, limitations, commands, and file
responsibilities; FRONTEND_FILES.md contains complete current source/config/test
files with absolute paths. README.md contains setup and verification commands.