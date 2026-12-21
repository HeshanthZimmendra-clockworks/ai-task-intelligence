# Backend API integration contract

Inspected from the current backend source on 2026-12-21, not inferred from the UI.
Base URL: `http://127.0.0.1:8000/api/v1`. Health routes are outside this prefix.
All bodies and successful responses are JSON except DELETE responses (204, empty).
`private` means `Authorization: Bearer <access_token>` is required. Ownership is
derived from the authenticated user, never supplied by the frontend.

## Endpoints

The response types and query groups below are defined in the following sections.
Common errors apply to every API route; route-specific errors are also listed.

| Method | Path relative to API base | Auth | Request body | Query | Success | Feature / additional errors |
| --- | --- | --- | --- | --- | --- | --- |
| POST | `/auth/google` | Public | `{credential: string}` (1–16384 characters; no extra fields) | None | 200 Token | Google login; 401 invalid credential, 403 inactive account, 409 email/account conflict, 503 Google unavailable |
| GET | `/auth/me` | Private | None | None | 200 User | Restore/validate current session |
| POST | `/tasks` | Private | TaskCreate | None | 201 Task | Create task |
| GET | `/tasks` | Private | None | TaskQuery | 200 TaskPage | Listing, filtering, sorting, pagination |
| GET | `/tasks/search` | Private | None | TaskQuery | 200 TaskPage | Alias of task listing; substring search |
| GET | `/tasks/{task_id}` | Private | None | None | 200 Task | Details; 404 missing/not owned |
| PATCH | `/tasks/{task_id}` | Private | TaskUpdate | None | 200 Task | Edit/progress/status; 404 missing/not owned |
| DELETE | `/tasks/{task_id}` | Private | None | None | 204 empty | Confirm deletion; 404 missing/not owned |
| GET | `/tasks/{task_id}/blockers` | Private | None | None | 200 Blocker[] | Task blockers; 404 missing/not owned task |
| POST | `/tasks/{task_id}/blockers` | Private | `{description: string}` (trimmed, 1–2000 characters; no extra fields) | None | 201 Blocker | Add blocker; 404 missing/not owned task |
| PATCH | `/tasks/{task_id}/blockers/{blocker_id}` | Private | `{is_resolved: boolean}` (required; no extra fields) | None | 200 Blocker | Resolve/reopen; 404 task/blocker missing/not owned |
| DELETE | `/tasks/{task_id}/blockers/{blocker_id}` | Private | None | None | 204 empty | Delete blocker; 404 task/blocker missing/not owned |
| GET | `/tasks/{task_id}/activities` | Private | None | limit | 200 Activity[] | Task history; 404 missing/not owned task |
| GET | `/dashboard/summary` | Private | None | None | 200 Summary | All ten summary metrics |
| GET | `/dashboard/status-breakdown` | Private | None | None | 200 `{status: Status, count: number}[]` | Status distribution; all five categories included |
| GET | `/dashboard/priority-breakdown` | Private | None | None | 200 `{priority: Priority, count: number}[]` | Priority distribution; all four categories included |
| GET | `/dashboard/overdue` | Private | None | page, page_size | 200 TaskPage | Overdue tasks, earliest due date then ID ascending |
| GET | `/dashboard/activities` | Private | None | limit | 200 Activity[] | Recent workspace activity |
| GET | `http://127.0.0.1:8000/health` | Public | None | None | 200 `{status: "healthy", application: string}` | Liveness (does not check DB) |
| GET | `http://127.0.0.1:8000/health/ready` | Public | None | None | 200 `{status: "ready"}` | DB readiness; database errors use the common envelope |

## Query parameters

TaskQuery:

| Name | Type, default, limits |
| --- | --- |
| search | Optional string; maximum 150; case-insensitive literal substring in title OR description; `%`, `_`, and backslash are escaped |
| task_status | Optional Status; parameter is **task_status**, not status |
| priority | Optional Priority |
| page | Integer >= 1; default 1 |
| page_size | Integer 1–100; default 20 |
| sort_by | created_at (default), due_date, title, priority, status |
| sort_order | asc or desc (default) |

`limit`: integer 1–100, default 20, for both activity endpoints.
Dashboard overdue accepts the same page/page_size constraints as tasks.
Task sort ties use ID ascending; null due dates sort last. Enum sorting uses
PostgreSQL's declared enum order, rather than alphabetical labels.

## Exact response structures

`Status = "TODO" | "IN_PROGRESS" | "BLOCKED" | "COMPLETED" | "CANCELLED"`.
`Priority = "LOW" | "MEDIUM" | "HIGH" | "URGENT"`.
Datetime fields serialize as ISO 8601 strings; nullable fields are explicit below.

```typescript
type User = {
  id: number; email: string; full_name: string;
  profile_picture: string | null; is_active: boolean;
}
type Token = { access_token: string; token_type: string; user: User }
type Task = {
  id: number; title: string; description: string | null;
  priority: Priority; status: Status; progress_percentage: number;
  due_date: string | null; started_at: string | null; completed_at: string | null;
  created_at: string; updated_at: string;
}
type TaskPage = {
  items: Task[]; total: number; page: number; page_size: number; total_pages: number;
}
type Blocker = {
  id: number; task_id: number; description: string; is_resolved: boolean;
  created_at: string; resolved_at: string | null;
}
type Activity = {
  id: number; task_id: number; activity_type: string;
  old_value: string | null; new_value: string | null;
  description: string | null; created_at: string;
}
type Summary = {
  total_tasks: number; todo_tasks: number; in_progress_tasks: number;
  blocked_tasks: number; completed_tasks: number; cancelled_tasks: number;
  overdue_tasks: number; unresolved_blockers: number;
  completion_rate: number; average_progress: number;
}
```

TaskCreate requires only `title`: trimmed string, 1–150 characters. Optional fields:
`description` (string or null, maximum 20000), `priority` (default MEDIUM),
`status` (default TODO), `progress_percentage` (integer 0–100, default 0),
`due_date` (timezone-aware datetime or null, default null). Unknown fields fail.
Dates without timezone offsets fail validation; convert a local datetime input
to an ISO UTC string before submission.

TaskUpdate accepts the same fields, all optional. Omission leaves a field unchanged.
Only description/due_date may explicitly be null. An empty update is allowed.
Read-only fields and user_id must never be sent in mutation payloads.

## Business rules affecting UI

- Explicit status wins over progress. COMPLETED forces 100% and sets first
  completion/start times. TODO forces 0% and clears both times.
- Progress-only changes reaching 100 complete a task; reducing completed progress
  reopens it IN_PROGRESS. Positive progress starts a TODO task.
- Leaving COMPLETED clears completion time. IN_PROGRESS preserves/sets first start
  time. Non-completed tasks with progress 100 are capped to 99.
- Do not repeat this state machine in the frontend. Render mutation responses and
  invalidate task lists, details, summary, distributions, overdue, and activities.
- Adding/resolving/deleting a blocker does not change task status. Resolution sets
  resolved_at; reopening clears it; repeated identical resolution is idempotent.
- Task deletion cascades blockers, activities, and stored AI insights. There is no
  restore route or permanent deletion audit outside the removed task.
- Completion rate is completed / all owned tasks * 100 (including cancelled).
  Average progress includes all owned tasks; both round to two decimal places.
  Empty dashboards return zero values, and empty task pages have total_pages=0.
- Overdue means due_date strictly before server UTC now, excluding COMPLETED,
  CANCELLED, and null due dates. The browser clock is not the source of truth.
- Activities are newest first, with descending ID ties. Field changes use uppercase
  field names. Blocker event types are BLOCKER_CREATED, BLOCKER_RESOLVED,
  BLOCKER_REOPENED, BLOCKER_DELETED; creation uses TASK_CREATED.
- Activity payloads have task_id, but no task title or general metadata object.
- Models use PostgreSQL BIGINT IDs, serialized as JSON numbers. Current frontend
  integration must preserve these numbers; IDs above JS safe integer precision
  would require an explicit coordinated backend string-ID contract.

## Errors and authorization

All application errors use:

```typescript
type ApiError = {
  error: {
    code: string;
    message: string;
    details: Record<string, unknown>[] | null;
  };
}
```

| Status | Meaning / frontend behavior |
| --- | --- |
| 401 | Missing/expired/invalid token or invalid Google credential. Clear authenticated session/cache and obtain a new Google credential; do not retry private requests blindly. WWW-Authenticate: Bearer is supplied. |
| 403 | Inactive user. Clear session and explain account restriction. |
| 404 | Task/blocker absent or belongs to another user. Show unavailable resource. |
| 409 | Account race/email conflict or integrity conflict. Show error.message. |
| 422 | VALIDATION_ERROR, message Request validation failed. details contains `{loc, msg, type}` entries; associate body/query locations with fields. |
| 500 | INTERNAL_ERROR; sanitized message. Show retry option and request ID. |
| 503 | DATABASE_UNAVAILABLE or HTTP_503 for unavailable Google. Retry transient reads with a limit; never automatically retry POST mutations. |

Other HTTP exceptions use code HTTP_<status>. Error responses carry
X-Request-ID; CORS exposes it. Network/timeouts have no response envelope and
must be handled separately. Authorization uses task ownership in every repository
query or parent-task service check. Unowned legacy tasks remain hidden.

## Authentication / CORS

Google Identity Services supplies an ID credential; send it as credential to
/auth/google. Backend verifies it through google-auth using GOOGLE_CLIENT_ID,
checks issuer/audience/verified email/subject, and updates or creates the user.
It returns an HS256 JWT with sub, iat, exp. JWT signing secrets stay on the backend.
The current configured expiry is 60 minutes; frontend must respect token expiry
and handle 401, rather than hardcode that duration.

No refresh, logout, revocation, auth-code redirect, or session-cookie endpoints
exist. Logout clears client session and query cache. The implemented session design
uses in-memory tokens, which require Google
reauthentication after a full reload; /auth/me alone cannot recover a lost token.
Silent Google reauthentication can be attempted but is subject to browser/account
consent. Durable HttpOnly cookie restoration would need a backend contract change.

Configured allowed origins were inspected without disclosing secrets:
http://localhost:5173 and http://localhost:3000. Use localhost:5173 for Vite, not
127.0.0.1:5173 or an automatically incremented port. The backend URL may still use
127.0.0.1:8000. Allowed methods: GET, POST, PATCH, DELETE, OPTIONS; allowed headers:
Authorization, Content-Type; allow_credentials=False (bearer headers, no cookies).

## Unsupported capabilities / required decisions

- TaskAIInsight exists only as a database model/relationship. No schemas, router,
  service, generation provider, or retrieval endpoint exists. Expose an unavailable
  state until an owner-scoped API is implemented. Never generate substitute text.
- No time-series analytics endpoint; do not label current distributions or recent
  activities as historical productivity trends.
- No global blocker collection, severity, or description-edit endpoint. A workspace
  blocker page should select a task and load its blockers. A cross-workspace feed
  would require a paginated owner-scoped backend endpoint; avoid N+1 fetching.
- Global activity is a limited recent feed (max 100), not paginated full history.
- Recent tasks are available through /tasks sorted by created_at desc; no separate
  recent-tasks endpoint is needed.
- Backend checked-in openapi.json has the same schemas/paths but differs from the
  runtime path definitions. Use current source/runtime schema as authoritative;
  docs/openapi.current.json is an export generated during this inspection.

Source map: backend/app/main.py; api/v1/*.py; schemas/*.py; models/*.py;
service/*.py; repositories/*.py; core/{config,security,dependencies,errors}.py;
db/{base,database}.py. Existing backend integration/deployment docs and all four
migrations were also inspected. No backend files or migrations were changed.
