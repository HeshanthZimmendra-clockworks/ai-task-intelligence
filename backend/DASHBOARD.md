# Dashboard API

All routes require `Authorization: Bearer <access_token>` using the token
returned by `POST /api/v1/auth/google`. Missing, invalid, expired, or unknown-user
tokens return 401. Inactive users receive 403.

| GET endpoint | Response |
| --- | --- |
| `/api/v1/dashboard/summary` | Task counts, overdue count, unresolved blocker count, completion rate, average progress |
| `/api/v1/dashboard/status-breakdown` | Array of `{status, count}` for every status, including zero counts |
| `/api/v1/dashboard/priority-breakdown` | Array of `{priority, count}` for every priority, including zero counts |
| `/api/v1/dashboard/overdue?page=1&page_size=20` | `{items, total, page, page_size, total_pages}` using the existing task response schema |
| `/api/v1/dashboard/activities?limit=20` | Array of existing activity response objects, newest first |

The summary fields are `total_tasks`, `todo_tasks`, `in_progress_tasks`,
`blocked_tasks`, `completed_tasks`, `cancelled_tasks`, `overdue_tasks`,
`unresolved_blockers`, `completion_rate`, and `average_progress`.
Completion rate is completed tasks divided by all owned tasks (including cancelled
tasks), expressed as a percentage. Average progress includes all owned tasks.
Both values round to two decimal places and are zero for an empty dashboard.

Overdue means a due date strictly before the current UTC time, excluding completed
and cancelled tasks. Tasks without deadlines are excluded. Results sort by due
date then task ID. Page numbers start at 1; page size and activity limit must be
between 1 and 100. Invalid pagination returns 422. Empty result sets have zero
total pages. Activity ties sort by descending activity ID.

Every query filters by authenticated task ownership, including blockers and
activities. Task creation assigns the authenticated user; all task, blocker and
activity routes enforce ownership. Unowned legacy tasks remain excluded.

The additive users/ownership migration must be applied before using private APIs.
See DEPLOYMENT.md for the safe migration and legacy adoption procedure.
Interactive contracts and response schemas are available at `/docs`.

Run the tests with `python -m unittest discover -s tests -v`. Dashboard tests use
an isolated SQLite database and do not connect to or modify PostgreSQL. PostgreSQL
deployment integration has not been exercised by these tests.
