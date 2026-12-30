# Admin access and one-time user approval

User sign-in remains Google-based. Every account, including existing users, must
be approved once. First Google sign-in creates a `pending` database record and
returns HTTP 403 without an application token. Admin approval permits subsequent
sign-ins. Rejection is permanent in the application's workflow: repeat sign-ins
cannot resubmit, and neither final decision can be changed through the API.

## Setup

From the repository root in PowerShell:

```powershell
cd backend
# Uses the PostgreSQL target in backend/.env. Stop existing API workers first.
.\.venv\Scripts\python.exe scripts\migrate_safely.py
.\.venv\Scripts\python.exe scripts\manage_admin.py your-admin@example.com
```

The setup command prompts twice for a password of at least 12 characters without
echoing it. Only a salted PBKDF2-SHA256 password hash (600,000 iterations) is stored
in `public.admins`. No default administrator, public registration endpoint, or
password in frontend configuration is provided. The admin identity is separate
from Google user identities, so approving a user cannot grant admin privileges.

Start/restart the backend and frontend after migration. Open
`http://localhost:5173/admin/login` and sign in with the email and password you
created. `/admin` shows pending requests by default, and approved/rejected history
in separate filters. New requests refresh every 20 seconds. Each decision requires
confirmation and records the reviewing administrator and timestamp.

Migration `0006_admin_approval` adds the admin table and approval fields without
deleting user data or tasks. All existing users start pending; even their existing
unexpired JWTs are blocked until approval. `is_active` still independently blocks
disabled accounts. Stop workers and take a provider backup before a production
release; deploy backend and frontend together. Migrations do not run at startup.

## Sessions and recovery

Admin JWTs expire after 30 minutes and are held only in tab memory. Admin tokens
cannot authorize user APIs, and user tokens cannot authorize admin APIs. Five
failed password attempts lock the admin account for 15 minutes in the database.
Passwords and hashes are excluded from API responses and request logs.

To reset a forgotten admin password, use the same database setup environment:

```powershell
.\.venv\Scripts\python.exe scripts\manage_admin.py your-admin@example.com --reset-password
```

This clears the login lockout and increments the admin token version, invalidating
all previously issued sessions for that admin. It does not reactivate a disabled
admin. Add another admin with the creation command if needed; administrators cannot
create other administrators through the web UI.

## API

- `POST /api/v1/admin/login`: email/password exchange.
- `GET /api/v1/admin/me`: current administrator.
- `GET /api/v1/admin/users?status=pending&page=1&page_size=20`: paginated requests;
  supports `pending`, `approved`, `rejected`, or no status for all users.
- `PATCH /api/v1/admin/users/{id}/decision`: JSON
  `{"approval_status":"approved"}` or `{"approval_status":"rejected"}`.
  An atomic pending-only update prevents competing admins from changing a final
  decision; already decided requests return HTTP 409.

All admin endpoints except login require an admin bearer token. Existing
`POST /api/v1/auth/google` returns a descriptive 403 for pending/rejected users;
approved users receive the normal access token and user profile.
