from datetime import datetime, timedelta, timezone
from unittest.mock import patch
import jwt
import pytest
from sqlalchemy import event
from app.core.config import settings
from app.core.security import create_access_token, verify_google_token
from app.models import Task, TaskActivityLog, User


def create(client, headers, **values):
    result = client.post("/api/v1/tasks", headers=headers, json={"title": "Sample", **values})
    assert result.status_code == 201, result.text
    return result.json()


def test_task_crud_activity_and_ownership(api):
    client, db, headers = api
    task = create(client, headers)
    assert db.get(Task, task["id"]).user_id == 1
    path = f"/api/v1/tasks/{task['id']}"
    assert client.get(path, headers=headers).status_code == 200
    assert client.patch(path, headers=headers, json={"priority": "HIGH"}).json()["priority"] == "HIGH"
    logs = client.get(path + "/activities", headers=headers).json()
    assert {log["activity_type"] for log in logs} >= {"TASK_CREATED", "PRIORITY"}
    other = {"Authorization": f"Bearer {create_access_token(2)}"}
    for method, body in (("get", None), ("patch", {"title": "stolen"}), ("delete", None)):
        kwargs = {"json": body} if body else {}
        assert getattr(client, method)(path, headers=other, **kwargs).status_code == 404
    assert client.get(path + "/activities", headers=other).status_code == 404
    assert client.get("/api/v1/tasks", headers=other).json()["total"] == 0
    assert client.delete(path, headers=headers).status_code == 204
    assert client.get(path, headers=headers).status_code == 404
    assert db.query(TaskActivityLog).count() == 0


def test_search_filter_sort_pagination(api):
    client, db, headers = api
    create(client, headers, title="Alpha", priority="HIGH")
    create(client, headers, title="Beta", status="BLOCKED")
    create(client, headers, title="100% literal")
    data = client.get("/api/v1/tasks/search?search=alpha&priority=HIGH", headers=headers).json()
    assert data["total"] == 1
    assert client.get("/api/v1/tasks/search?task_status=BLOCKED", headers=headers).json()["total"] == 1
    data = client.get("/api/v1/tasks?sort_by=title&sort_order=asc&page_size=1&page=2", headers=headers).json()
    assert data["total_pages"] == 3
    assert data["items"][0]["title"] == "Alpha"
    assert client.get("/api/v1/tasks/search", params={"search": "%"}, headers=headers).json()["total"] == 1
    assert client.get("/api/v1/tasks?sort_by=anything", headers=headers).status_code == 422


def test_lifecycle(api):
    client, db, headers = api
    task = create(client, headers)
    path = f"/api/v1/tasks/{task['id']}"
    started = client.patch(path, headers=headers, json={"status": "IN_PROGRESS"}).json()
    assert started["started_at"] and started["completed_at"] is None
    done = client.patch(path, headers=headers, json={"status": "COMPLETED", "progress_percentage": 50}).json()
    assert done["progress_percentage"] == 100 and done["completed_at"]
    again = client.patch(path, headers=headers, json={"status": "COMPLETED"}).json()
    assert again["completed_at"] == done["completed_at"]
    reopened = client.patch(path, headers=headers, json={"progress_percentage": 60}).json()
    assert reopened["status"] == "IN_PROGRESS" and reopened["completed_at"] is None
    reset = client.patch(path, headers=headers, json={"status": "TODO"}).json()
    assert reset["progress_percentage"] == 0 and reset["started_at"] is None
    assert client.patch(path, headers=headers, json={"progress_percentage": 100}).json()["status"] == "COMPLETED"
    completed = create(client, headers, status="COMPLETED")
    assert completed["completed_at"] and completed["progress_percentage"] == 100


@pytest.mark.parametrize("values", [{"title": None}, {"title": "  "}, {"priority": None},
    {"status": None}, {"progress_percentage": None}, {"progress_percentage": 101},
    {"due_date": "2026-01-01T12:00:00"}, {"user_id": 2}])
def test_invalid_updates(api, values):
    client, db, headers = api
    task = create(client, headers)
    result = client.patch(f"/api/v1/tasks/{task['id']}", headers=headers, json=values)
    assert result.status_code == 422
    assert result.json()["error"]["code"] == "VALIDATION_ERROR"


def test_nullable_fields_can_clear(api):
    client, db, headers = api
    task = create(client, headers, description="text", due_date="2027-01-01T12:00:00+02:00")
    result = client.patch(f"/api/v1/tasks/{task['id']}", headers=headers,
                          json={"description": None, "due_date": None}).json()
    assert result["description"] is None and result["due_date"] is None


def test_blockers_and_isolation(api):
    client, db, headers = api
    task = create(client, headers)
    path = f"/api/v1/tasks/{task['id']}/blockers"
    created = client.post(path, headers=headers, json={"description": "Needs input"})
    assert created.status_code == 201
    blocker = created.json()
    item = path + f"/{blocker['id']}"
    other = {"Authorization": f"Bearer {create_access_token(2)}"}
    assert client.get(path, headers=other).status_code == 404
    assert client.post(path, headers=other, json={"description": "hack"}).status_code == 404
    assert client.patch(item, headers=other, json={"is_resolved": True}).status_code == 404
    assert client.delete(item, headers=other).status_code == 404
    resolved = client.patch(item, headers=headers, json={"is_resolved": True}).json()
    assert resolved["resolved_at"]
    assert client.patch(item, headers=headers, json={"is_resolved": True}).json()["resolved_at"] == resolved["resolved_at"]
    assert client.patch(item, headers=headers, json={"is_resolved": False}).json()["resolved_at"] is None
    logs = client.get(f"/api/v1/tasks/{task['id']}/activities", headers=headers).json()
    assert {log["activity_type"] for log in logs} >= {"BLOCKER_CREATED", "BLOCKER_RESOLVED", "BLOCKER_REOPENED"}
    second = create(client, headers)
    assert client.patch(f"/api/v1/tasks/{second['id']}/blockers/{blocker['id']}", headers=headers,
                        json={"is_resolved": True}).status_code == 404
    assert client.delete(item, headers=headers).status_code == 204


def test_auth_me_and_expired_invalid_jwt(api):
    client, db, headers = api
    assert client.get("/api/v1/auth/me", headers=headers).json()["id"] == 1
    now = datetime.now(timezone.utc)
    tokens = ["invalid", jwt.encode({"sub": "1", "iat": now-timedelta(hours=2), "exp": now-timedelta(hours=1)},
                settings.JWT_SECRET_KEY, algorithm="HS256"),
              jwt.encode({"sub": "1", "iat": now}, settings.JWT_SECRET_KEY, algorithm="HS256"),
              jwt.encode({"sub": "1", "iat": now, "exp": now+timedelta(hours=1)}, "wrong-secret-at-least-32-characters", algorithm="HS256")]
    for token in tokens:
        result = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert result.status_code == 401
        assert result.headers["www-authenticate"] == "Bearer"
    for path in ("/api/v1/tasks", "/api/v1/tasks/search", "/api/v1/tasks/1", "/api/v1/tasks/1/activities", "/api/v1/tasks/1/blockers"):
        assert client.get(path).status_code == 401


def test_google_login_profile_sync_conflict_and_inactive(api):
    client, db, headers = api
    info = {"sub": "new-sub", "email": "new@example.com", "name": "New User"}
    with patch("app.service.auth_service.verify_google_token", return_value=info):
        pending = client.post("/api/v1/auth/google", json={"credential": "google-token"})
        assert pending.status_code == 403
        user = db.query(User).filter(User.google_id == "new-sub").one()
        user.approval_status = "approved"
        db.commit()
        login = client.post("/api/v1/auth/google", json={"credential": "google-token"})
        assert login.status_code == 200, login.text
        assert login.json()["user"]["full_name"] == "New User"
        info["name"] = "Updated Name"
        assert client.post("/api/v1/auth/google", json={"credential": "token"}).json()["user"]["full_name"] == "Updated Name"
        db.get(User, login.json()["user"]["id"]).is_active = False
        db.commit()
        assert client.post("/api/v1/auth/google", json={"credential": "token"}).status_code == 403
    with patch("app.service.auth_service.verify_google_token", return_value={"sub": "intruder", "email": "1@example.com"}):
        assert client.post("/api/v1/auth/google", json={"credential": "token"}).status_code == 409
    with patch("app.service.auth_service.verify_google_token", side_effect=ValueError()):
        assert client.post("/api/v1/auth/google", json={"credential": "token"}).status_code == 401


@pytest.mark.parametrize("field,value", [("iss", "evil"), ("aud", "wrong"), ("email_verified", False), ("sub", "")])
def test_google_claim_validation(field, value):
    info = {"iss": "https://accounts.google.com", "aud": settings.GOOGLE_CLIENT_ID,
            "email_verified": True, "sub": "123", "email": "user@example.com"}
    info[field] = value
    with patch("app.core.security.id_token.verify_oauth2_token", return_value=info):
        with pytest.raises(ValueError):
            verify_google_token("token")


def test_cors_health_errors_and_redaction(api):
    client, db, headers = api
    assert client.get("/health").status_code == 200
    assert client.get("/health/ready").status_code == 200
    response = client.options("/api/v1/tasks", headers={"Origin": "http://localhost:5173",
        "Access-Control-Request-Method": "POST", "Access-Control-Request-Headers": "authorization,content-type"})
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
    response = client.get("/api/v1/tasks", headers={"Origin": "http://localhost:5173"})
    assert response.status_code == 401 and response.headers["access-control-allow-origin"] == "http://localhost:5173"
    assert "access-control-allow-origin" not in client.get("/health", headers={"Origin": "https://evil.example"}).headers
    assert client.get("/unknown").json()["error"]["code"] == "HTTP_404"
    with patch("app.api.v1.tasks.task_service.search_tasks", side_effect=RuntimeError("secret-database-password")):
        response = client.get("/api/v1/tasks", headers=headers)
        assert response.status_code == 500 and "secret-database-password" not in response.text


def test_task_and_log_transaction_rollback(api):
    client, db, headers = api
    def fail(mapper, connection, target):
        raise RuntimeError("Simulated activity failure")
    event.listen(TaskActivityLog, "before_insert", fail)
    try:
        result = client.post("/api/v1/tasks", headers=headers, json={"title": "Rollback"})
        assert result.status_code == 500
    finally:
        event.remove(TaskActivityLog, "before_insert", fail)
    assert db.query(Task).count() == 0
    assert db.query(TaskActivityLog).count() == 0


def test_unowned_legacy_tasks_are_not_claimable(api):
    client, db, headers = api
    task = Task(title="Legacy", user_id=None)
    db.add(task)
    db.commit()
    assert client.get(f"/api/v1/tasks/{task.id}", headers=headers).status_code == 404
    assert client.get("/api/v1/dashboard/summary", headers=headers).json()["total_tasks"] == 0


def test_dashboard_aggregates_real_api_writes(api):
    client, db, headers = api
    past = "2020-01-01T12:00:00Z"
    task = create(client, headers, due_date=past, priority="URGENT")
    create(client, headers, status="COMPLETED", due_date=past)
    create(client, headers, status="CANCELLED", due_date=past)
    other = {"Authorization": f"Bearer {create_access_token(2)}"}
    create(client, other, due_date=past)
    client.post(f"/api/v1/tasks/{task['id']}/blockers", headers=headers, json={"description": "Open"})
    summary = client.get("/api/v1/dashboard/summary", headers=headers).json()
    assert summary["total_tasks"] == 3
    assert summary["completed_tasks"] == 1
    assert summary["cancelled_tasks"] == 1
    assert summary["overdue_tasks"] == 1
    assert summary["unresolved_blockers"] == 1
    assert summary["completion_rate"] == 33.33
    assert summary["average_progress"] == 33.33
    assert client.get("/api/v1/dashboard/overdue", headers=headers).json()["total"] == 1
    assert sum(row["count"] for row in client.get("/api/v1/dashboard/status-breakdown", headers=headers).json()) == 3
    assert all(row["task_id"] != 4 for row in client.get("/api/v1/dashboard/activities", headers=headers).json())


def test_progress_on_create_and_blocker_rollback(api):
    client, db, headers = api
    task = create(client, headers, progress_percentage=25)
    assert task["status"] == "IN_PROGRESS" and task["started_at"]
    complete = create(client, headers, progress_percentage=100)
    assert complete["status"] == "COMPLETED" and complete["completed_at"]
    def fail(mapper, connection, target):
        raise RuntimeError("Activity failure")
    event.listen(TaskActivityLog, "before_insert", fail)
    try:
        result = client.post(f"/api/v1/tasks/{task['id']}/blockers", headers=headers, json={"description": "Rollback"})
        assert result.status_code == 500
    finally:
        event.remove(TaskActivityLog, "before_insert", fail)
    assert client.get(f"/api/v1/tasks/{task['id']}/blockers", headers=headers).json() == []


def test_update_failure_rolls_back_task_and_activity(api):
    client, db, headers = api
    task = create(client, headers)
    def fail(mapper, connection, target):
        raise RuntimeError("Activity insert failed")
    event.listen(TaskActivityLog, "before_insert", fail)
    try:
        result = client.patch(f"/api/v1/tasks/{task['id']}", headers=headers, json={"title": "Must rollback"})
        assert result.status_code == 500
    finally:
        event.remove(TaskActivityLog, "before_insert", fail)
    assert client.get(f"/api/v1/tasks/{task['id']}", headers=headers).json()["title"] == "Sample"
    assert db.query(TaskActivityLog).count() == 1


def test_transient_errors_are_sanitized(api):
    from sqlalchemy.exc import OperationalError
    from app.core.security import GoogleUnavailableError
    client, db, headers = api
    with patch("app.api.v1.tasks.task_service.search_tasks", side_effect=OperationalError("secret-sql", {}, Exception("secret-password"))):
        response = client.get("/api/v1/tasks", headers={**headers, "Origin": "http://localhost:5173"})
        assert response.status_code == 503
        assert response.json()["error"]["code"] == "DATABASE_UNAVAILABLE"
        assert "secret" not in response.text
        assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
    with patch("app.service.auth_service.verify_google_token", side_effect=GoogleUnavailableError()):
        assert client.post("/api/v1/auth/google", json={"credential": "token"}).status_code == 503


def test_valid_google_claims_use_configured_audience():
    info = {"iss": "https://accounts.google.com", "aud": settings.GOOGLE_CLIENT_ID,
            "email_verified": True, "sub": "123", "email": "user@example.com"}
    with patch("app.core.security.id_token.verify_oauth2_token", return_value=info) as verifier:
        assert verify_google_token("credential") == info
        assert verifier.call_args.args[0] == "credential"
        assert verifier.call_args.args[2] == settings.GOOGLE_CLIENT_ID


def test_creation_cannot_supply_ownership(api):
    client, db, headers = api
    assert client.post("/api/v1/tasks", headers=headers, json={"title": "x", "user_id": 2}).status_code == 422
    assert db.query(Task).count() == 0
