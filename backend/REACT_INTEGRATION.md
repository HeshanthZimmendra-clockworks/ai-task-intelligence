# React integration guide

The API base is `http://127.0.0.1:8000/api/v1` locally and
`https://<your-render-service>.onrender.com/api/v1` in deployment.
Configure `CORS_ORIGINS` with the exact React origin, including port locally.
Interactive documentation is `/docs`; machine-readable schemas are `/openapi.json`
and the checked-in `openapi.json`. Requests and responses use JSON. All private
requests use `Authorization: Bearer <access_token>`. No frontend-supplied user ID
is accepted. A missing resource and another user's resource both return 404.

## Google login and session

Obtain a Google Identity Services ID credential in React using the configured Web
client ID. Send it to the only public authentication endpoint:

```http
POST /api/v1/auth/google
Content-Type: application/json

{"credential":"<Google ID credential>"}
```

Response 200:

```json
{"access_token":"<JWT>","token_type":"bearer","user":{"id":1,"email":"person@example.com","full_name":"Person","profile_picture":null,"is_active":true}}
```

`GET /api/v1/auth/me` returns the same user object for the current bearer token.
Keep the access token in memory. On expiry or 401, clear the session and obtain a
new Google credential. There is no refresh token or server-side token revocation;
logout clears client memory. A previously issued JWT remains valid until expiry
unless the account is deactivated or the signing secret changes. Do not put
credentials in query strings or logs.

```javascript
const API = 'http://127.0.0.1:8000/api/v1';
async function request(path, token, options = {}) {
  const response = await fetch(`${API}${path}`, {
    ...options,
    headers: {
      ...(options.body ? { 'Content-Type': 'application/json' } : {}),
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...options.headers,
    },
  });
  if (response.status === 204) return null;
  const data = await response.json();
  if (!response.ok) {
    const error = new Error(data.error?.message || 'Request failed');
    error.status = response.status;
    error.details = data.error?.details;
    throw error;
  }
  return data;
}
```

## Task contract

| Method | Path | Request | Success |
| --- | --- | --- | --- |
| POST | `/tasks` | Task create JSON | 201 task |
| GET | `/tasks` | Query parameters below | 200 task page |
| GET | `/tasks/search` | Same query parameters | 200 task page |
| GET | `/tasks/{id}` | None | 200 task |
| PATCH | `/tasks/{id}` | Partial task JSON | 200 task |
| DELETE | `/tasks/{id}` | None | 204 empty |

Create example (only `title` is required):

```json
{"title":"Ship dashboard","description":"Connect React","priority":"HIGH","status":"TODO","progress_percentage":0,"due_date":"2027-01-01T12:00:00Z"}
```

Task response example:

```json
{"id":1,"title":"Ship dashboard","description":"Connect React","priority":"HIGH","status":"TODO","progress_percentage":0,"due_date":"2027-01-01T12:00:00Z","started_at":null,"completed_at":null,"created_at":"2026-12-21T12:00:00Z","updated_at":"2026-12-21T12:00:00Z"}
```

Statuses: `TODO`, `IN_PROGRESS`, `BLOCKED`, `COMPLETED`, `CANCELLED`.
Priorities: `LOW`, `MEDIUM`, `HIGH`, `URGENT`. Default priority is MEDIUM and
status is TODO. Titles are trimmed, nonempty, at most 150 characters; descriptions
are at most 20,000 characters. Progress is 0–100. Due dates must include a timezone
and are normalized to UTC. PATCH accepts the same fields, all optional; only
`description` and `due_date` may explicitly be null. Unknown fields return 422.

Query parameters: `search` (literal substring of title/description, max 150),
`task_status`, `priority`, `page` (default 1), `page_size` (default 20, max 100),
`sort_by` (`created_at`, `due_date`, `title`, `priority`, `status`), and `sort_order`
(`asc` or `desc`, default desc). Sort defaults to created_at; ties use task ID and
null due dates sort last. Priority/status sort uses the database enum's declared
order. For semantic urgency order, the enum is LOW, MEDIUM, HIGH, URGENT.

Example: `/tasks/search?search=dashboard&task_status=TODO&priority=HIGH&page=1&page_size=20`.
Page response:

```json
{"items":[],"total":0,"page":1,"page_size":20,"total_pages":0}
```

Explicit status takes precedence over progress. COMPLETED forces 100% and sets
completion/start timestamps; repeated completion preserves the completion time.
TODO resets progress and clears start/completion timestamps. Reopening clears
completion; IN_PROGRESS sets the first start timestamp. Leaving COMPLETED without
a lower progress value caps progress at 99. Progress alone reaching 100 completes
the task; reducing completed progress reopens it; nonzero progress starts a TODO
task. BLOCKED/CANCELLED do not automatically resolve blockers. Creating or resolving
a blocker does not silently change task status.

## Blockers and activities

| Method | Path | Request | Success |
| --- | --- | --- | --- |
| POST | `/tasks/{id}/blockers` | `{"description":"Waiting for review"}` | 201 blocker |
| GET | `/tasks/{id}/blockers` | None | 200 blocker array |
| PATCH | `/tasks/{id}/blockers/{blocker_id}` | `{"is_resolved":true}` or false | 200 blocker |
| DELETE | `/tasks/{id}/blockers/{blocker_id}` | None | 204 empty |
| GET | `/tasks/{id}/activities?limit=20` | limit 1–100 | 200 activity array |

Blocker descriptions are trimmed and must contain 1–2000 characters.
Blocker response:

```json
{"id":1,"task_id":1,"description":"Waiting for review","is_resolved":false,"created_at":"2026-12-21T12:00:00Z","resolved_at":null}
```

Resolution sets `resolved_at`; reopening clears it; repeating the same resolution
is idempotent. Activity response:

```json
[{"id":1,"task_id":1,"activity_type":"TASK_CREATED","old_value":null,"new_value":"Ship dashboard","description":null,"created_at":"2026-12-21T12:00:00Z"}]
```

Task field changes use uppercase field names (`STATUS`, `PRIORITY`,
`PROGRESS_PERCENTAGE`, `DUE_DATE`, etc.). Blocker events are `BLOCKER_CREATED`,
`BLOCKER_RESOLVED`, `BLOCKER_REOPENED`, and `BLOCKER_DELETED`. Activities are
newest first. Task deletion cascades child records, including activity history;
there is no permanent deletion audit outside the deleted task.

## Dashboard

| GET path | Response |
| --- | --- |
| `/dashboard/summary` | Summary object below |
| `/dashboard/status-breakdown` | `[{"status":"TODO","count":2}, ...]` including all statuses |
| `/dashboard/priority-breakdown` | `[{"priority":"LOW","count":0}, ...]` including all priorities |
| `/dashboard/overdue?page=1&page_size=20` | Task page, earliest deadline first |
| `/dashboard/activities?limit=20` | Activity array, newest first |

```json
{"total_tasks":10,"todo_tasks":2,"in_progress_tasks":3,"blocked_tasks":1,"completed_tasks":3,"cancelled_tasks":1,"overdue_tasks":2,"unresolved_blockers":1,"completion_rate":30.0,"average_progress":48.0}
```

All analytics use only the signed-in user's data. Overdue excludes completed,
cancelled and undated tasks. Completion rate divides completed by all owned tasks,
including cancelled. Average progress includes every owned task. Empty dashboard
rates and counts are zero. Legacy tasks without ownership are hidden.

## Errors and health

All application errors use:

```json
{"error":{"code":"HTTP_404","message":"Task not found","details":null}}
```

Validation returns 422 with code `VALIDATION_ERROR`, message `Request validation
failed`, and a list of `{loc,msg,type}` in details. 401 means missing/expired/invalid
credentials; 403 means an inactive account; 404 means unavailable resource; 409
means an account/record conflict; 503 means temporary Google/database failure;
500 means an unexpected server failure. Retry transient reads with backoff; do
not automatically retry non-idempotent POSTs. Use `X-Request-ID` when reporting
errors. Sensitive request input is omitted from validation errors.

`GET /health` and `/health/ready` are public liveness and database readiness probes.
See `DEPLOYMENT.md` for production secrets, migrations and legacy adoption.
