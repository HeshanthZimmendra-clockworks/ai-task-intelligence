import unittest

from sqlalchemy.orm import configure_mappers

from app.db.base import Base
from app.models import Task, TaskActivityLog, TaskAIInsight, TaskBlocker


class ModelRelationshipTests(unittest.TestCase):
    def test_task_relationships_resolve_to_public_schema(self):
        configure_mappers()

        self.assertEqual(
            set(Base.metadata.tables),
            {"public.users", "public.tasks", "public.task_blockers",
             "public.task_activity_logs", "public.task_ai_insights", "public.ai_model_calls", "public.admins"},
        )
        task = Task(title="Relationship regression")
        for attribute, model, values in (
            ("blockers", TaskBlocker, {"description": "Blocked"}),
            ("activity_logs", TaskActivityLog, {"activity_type": "CREATED"}),
            ("ai_insights", TaskAIInsight,
             {"insight_type": "SUMMARY", "insight": "Summary"}),
        ):
            with self.subTest(relationship=attribute):
                foreign_key = next(iter(model.__table__.c.task_id.foreign_keys))
                self.assertIs(foreign_key.column, Task.__table__.c.id)
                child = model(**values)
                getattr(task, attribute).append(child)
                self.assertIs(child.task, task)


if __name__ == "__main__":
    unittest.main()
