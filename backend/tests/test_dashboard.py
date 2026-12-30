import os
import unittest
from datetime import datetime, timedelta, timezone

# Keep API tests independent of local credentials and external services.
for key, value in {
    "DB_HOST": "localhost", "DB_NAME": "test", "DB_USER": "test",
    "DB_PASSWORD": "test", "GOOGLE_CLIENT_ID": "test-client",
    "JWT_SECRET_KEY": "dashboard-test-secret-at-least-32-characters",
}.items():
    os.environ.setdefault(key, value)

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.security import create_access_token
from app.db.base import Base
from app.db.database import get_db
from app.main import app
from app.models import Task, TaskActivityLog, TaskBlocker, User
from app.models.enums import TaskPriority, TaskStatus


class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://", connect_args={"check_same_thread": False},
            poolclass=StaticPool,
            execution_options={"schema_translate_map": {"public": None}},
        )
        Base.metadata.create_all(self.engine)
        self.db = Session(self.engine)
        self.db.add_all([
            User(id=i, google_id=str(i), email=f"{i}@example.com", full_name="Test", approval_status="approved")
            for i in (1, 2, 3)
        ])
        now = datetime.now(timezone.utc)
        self.db.add_all([
            Task(id=1, title="Overdue", user_id=1, status=TaskStatus.TODO,
                 priority=TaskPriority.HIGH, due_date=now - timedelta(days=2)),
            Task(id=2, title="Done", user_id=1, status=TaskStatus.COMPLETED,
                 progress_percentage=100, due_date=now - timedelta(days=3)),
            Task(id=3, title="Cancelled", user_id=1, status=TaskStatus.CANCELLED,
                 due_date=now - timedelta(days=4)),
            Task(id=4, title="No deadline", user_id=1, status=TaskStatus.IN_PROGRESS,
                 progress_percentage=40),
            Task(id=5, title="Other user's task", user_id=2,
                 due_date=now - timedelta(days=5)),
            Task(id=6, title="Future", user_id=1, due_date=now + timedelta(days=2)),
        ])
        self.db.flush()
        self.db.add_all([
            TaskBlocker(id=1, task_id=1, description="Open"),
            TaskBlocker(id=2, task_id=1, description="Resolved", is_resolved=True),
            TaskBlocker(id=3, task_id=5, description="Private"),
            TaskActivityLog(id=1, task_id=1, activity_type="CREATED", created_at=now),
            TaskActivityLog(id=2, task_id=1, activity_type="UPDATED", created_at=now),
            TaskActivityLog(id=3, task_id=5, activity_type="PRIVATE", created_at=now),
        ])
        self.db.commit()

        def override_db():
            yield self.db

        app.dependency_overrides[get_db] = override_db
        self.client = TestClient(app)
        self.headers = {"Authorization": f"Bearer {create_access_token(1)}"}

    def tearDown(self):
        self.client.close()
        app.dependency_overrides.clear()
        self.db.close()
        self.engine.dispose()

    def get(self, path, **kwargs):
        return self.client.get(f"/api/v1/dashboard/{path}", headers=self.headers, **kwargs)

    def test_summary_is_scoped_and_counts_each_task_once(self):
        response = self.get("summary")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "total_tasks": 5, "todo_tasks": 2, "in_progress_tasks": 1,
            "blocked_tasks": 0, "completed_tasks": 1, "cancelled_tasks": 1,
            "overdue_tasks": 1, "unresolved_blockers": 1,
            "completion_rate": 20.0, "average_progress": 28.0,
        })

    def test_breakdowns_include_zero_categories(self):
        statuses = self.get("status-breakdown").json()
        priorities = self.get("priority-breakdown").json()
        self.assertEqual(len(statuses), len(TaskStatus))
        self.assertEqual(len(priorities), len(TaskPriority))
        self.assertEqual(sum(item["count"] for item in statuses), 5)
        self.assertEqual(sum(item["count"] for item in priorities), 5)
        self.assertIn({"priority": "URGENT", "count": 0}, priorities)

    def test_overdue_excludes_terminal_future_and_unowned_tasks(self):
        data = self.get("overdue?page_size=1").json()
        self.assertEqual(data["total"], 1)
        self.assertEqual([task["id"] for task in data["items"]], [1])
        self.assertEqual(self.get("overdue?page=2&page_size=1").json()["items"], [])

    def test_recent_activities_are_scoped_and_stably_sorted(self):
        data = self.get("activities?limit=1").json()
        self.assertEqual([item["id"] for item in data], [2])

    def test_empty_dashboard(self):
        self.headers = {"Authorization": f"Bearer {create_access_token(3)}"}
        data = self.get("summary").json()
        self.assertTrue(all(value == 0 for value in data.values()))
        self.assertEqual(self.get("overdue").json()["total_pages"], 0)

    def test_authentication_required_on_all_routes(self):
        for path in ("summary", "status-breakdown", "priority-breakdown", "overdue", "activities"):
            response = self.client.get(f"/api/v1/dashboard/{path}")
            self.assertEqual(response.status_code, 401)
        self.headers = {"Authorization": "Bearer invalid"}
        self.assertEqual(self.get("summary").status_code, 401)
        self.headers = {"Authorization": f"Bearer {create_access_token(999)}"}
        self.assertEqual(self.get("summary").status_code, 401)

    def test_inactive_user_forbidden(self):
        self.db.get(User, 1).is_active = False
        self.db.commit()
        self.assertEqual(self.get("summary").status_code, 403)

    def test_pagination_validation(self):
        for path in ("overdue?page=0", "overdue?page_size=101", "activities?limit=0"):
            self.assertEqual(self.get(path).status_code, 422)


if __name__ == "__main__":
    unittest.main()
