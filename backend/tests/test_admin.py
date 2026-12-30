from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import pytest

from app.core.admin_security import hash_password, verify_password
from app.core.security import create_access_token
from app.models import Admin, User

PASSWORD = "test-admin-password-12345"


@pytest.fixture
def administrator(api):
    client, db, _ = api
    admin = Admin(email="admin@example.com", password_hash=hash_password(PASSWORD))
    db.add(admin)
    db.commit()
    response = client.post("/api/v1/admin/login", json={"email": "ADMIN@example.com", "password": PASSWORD})
    assert response.status_code == 200, response.text
    assert "password" not in response.text
    return admin, {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_admin_credentials_and_token_separation(api, administrator):
    client, db, user_headers = api
    admin, headers = administrator
    assert client.get("/api/v1/admin/me", headers=headers).json() == {"id": admin.id, "email": admin.email}
    for path in ("/api/v1/auth/me", "/api/v1/tasks", "/api/v1/dashboard/summary"):
        assert client.get(path, headers=headers).status_code == 401
    for path in ("/api/v1/admin/me", "/api/v1/admin/users"):
        assert client.get(path).status_code == 401
        assert client.get(path, headers=user_headers).status_code == 401
    assert client.patch("/api/v1/admin/users/1/decision", headers=user_headers, json={"approval_status": "rejected"}).status_code == 401
    assert admin.password_hash != PASSWORD
    assert verify_password(PASSWORD, admin.password_hash)
    assert not verify_password("wrong", admin.password_hash)
    assert not verify_password(PASSWORD, "malformed")
    assert hash_password(PASSWORD) != admin.password_hash
    for email, password in ((admin.email, "wrong"), ("unknown@example.com", PASSWORD)):
        result = client.post("/api/v1/admin/login", json={"email": email, "password": password})
        assert result.status_code == 401
        assert "access_token" not in result.json()


def test_pending_approval_and_repeated_signin(api, administrator):
    client, db, _ = api
    admin, headers = administrator
    info = {"sub": "requester", "email": "requester@example.com", "name": "Requester"}
    with patch("app.service.auth_service.verify_google_token", return_value=info):
        for _ in range(2):
            response = client.post("/api/v1/auth/google", json={"credential": "verified-google"})
            assert response.status_code == 403
            assert "awaiting admin approval" in response.text
            assert "access_token" not in response.json()
        user = db.query(User).filter(User.google_id == "requester").one()
        assert user.approval_status == "pending"
        pending_token = {"Authorization": f"Bearer {create_access_token(user.id)}"}
        for path in ("/api/v1/auth/me", "/api/v1/tasks", "/api/v1/dashboard/summary"):
            # Every existing protected route gates pending users, even with a valid old JWT.
            assert client.get(path, headers=pending_token).status_code == 403
        page = client.get("/api/v1/admin/users?status=pending", headers=headers).json()
        assert page["total"] == 1 and page["items"][0]["id"] == user.id
        result = client.patch(f"/api/v1/admin/users/{user.id}/decision", headers=headers, json={"approval_status": "approved"})
        assert result.status_code == 200
        assert result.json()["reviewed_by"] == admin.id and result.json()["reviewed_at"]
        reviewed_at = result.json()["reviewed_at"]
        for _ in range(2):
            response = client.post("/api/v1/auth/google", json={"credential": "verified-google"})
            assert response.status_code == 200
            assert response.json()["user"]["approval_status"] == "approved"
            assert client.get("/api/v1/tasks", headers={"Authorization": "Bearer " + response.json()["access_token"]}).status_code == 200
        final = client.patch(f"/api/v1/admin/users/{user.id}/decision", headers=headers, json={"approval_status": "rejected"})
        assert final.status_code == 409
        db.refresh(user)
        assert user.approval_status == "approved"
        assert user.reviewed_at.isoformat() == reviewed_at


def test_rejection_is_final_and_does_not_resubmit(api, administrator):
    client, db, _ = api
    _, headers = administrator
    user = db.get(User, 1)
    user.approval_status = "pending"  # Simulate a pre-migration user awaiting approval.
    db.commit()
    path = "/api/v1/admin/users/1/decision"
    assert client.patch(path, headers=headers, json={"approval_status": "rejected"}).status_code == 200
    assert client.patch(path, headers=headers, json={"approval_status": "approved"}).status_code == 409
    with patch("app.service.auth_service.verify_google_token", return_value={"sub": "1", "email": "1@example.com"}):
        for _ in range(2):
            response = client.post("/api/v1/auth/google", json={"credential": "token"})
            assert response.status_code == 403 and "rejected" in response.text
    assert client.get("/api/v1/tasks", headers={"Authorization": f"Bearer {create_access_token(1)}"}).status_code == 403
    assert client.get("/api/v1/admin/users?status=pending", headers=headers).json()["total"] == 0
    assert client.get("/api/v1/admin/users?status=rejected", headers=headers).json()["total"] == 1
    db.refresh(user)
    assert user.approval_status == "rejected"


def test_lockout_and_reset_revokes_admin_sessions(api, administrator):
    client, db, _ = api
    admin, headers = administrator
    for _ in range(5):
        assert client.post("/api/v1/admin/login", json={"email": admin.email, "password": "wrong"}).status_code == 401
    assert client.post("/api/v1/admin/login", json={"email": admin.email, "password": PASSWORD}).status_code == 401
    db.refresh(admin)
    assert admin.locked_until is not None
    admin.locked_until = datetime.now(timezone.utc) - timedelta(seconds=1)
    db.commit()
    assert client.post("/api/v1/admin/login", json={"email": admin.email, "password": PASSWORD}).status_code == 200
    admin.token_version += 1
    db.commit()
    assert client.get("/api/v1/admin/users", headers=headers).status_code == 401


def test_admin_filters_validation_and_inactive(api, administrator):
    client, db, _ = api
    admin, headers = administrator
    result = client.get("/api/v1/admin/users?status=approved&page_size=1&page=2", headers=headers)
    assert result.status_code == 200
    assert result.json()["total"] == 2 and len(result.json()["items"]) == 1
    for query in ("page=0", "page_size=101", "status=invalid"):
        assert client.get("/api/v1/admin/users?" + query, headers=headers).status_code == 422
    assert client.patch("/api/v1/admin/users/9999/decision", headers=headers, json={"approval_status": "approved"}).status_code == 404
    assert client.patch("/api/v1/admin/users/1/decision", headers=headers, json={"approval_status": "pending"}).status_code == 422
    assert client.patch("/api/v1/admin/users/1/decision", headers=headers, json={"approval_status": "approved", "is_admin": True}).status_code == 422
    admin.is_active = False
    db.commit()
    assert client.get("/api/v1/admin/me", headers=headers).status_code == 401
    assert client.post("/api/v1/admin/login", json={"email": admin.email, "password": PASSWORD}).status_code == 401
