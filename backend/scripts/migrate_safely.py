"""Snapshot existing records, apply additive migrations, verify preservation."""
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sqlalchemy import inspect, text
from app.db.database import engine

TABLES = ("tasks", "task_blockers", "task_activity_logs", "task_ai_insights", "users")


def snapshot():
    with engine.connect() as connection:
        existing = set(inspect(connection).get_table_names(schema="public"))
        data = {}
        for table in TABLES:
            if table in existing:
                rows = connection.execute(text(f"SELECT * FROM public.{table} ORDER BY id")).mappings()
                data[table] = json.loads(json.dumps([dict(row) for row in rows], default=str))
        return data


def main():
    # Operator must stop writers first; the snapshot is a record-preservation
    # safeguard, not a substitute for provider backups/PITR under concurrent writes.
    before = snapshot()
    folder = Path("backups")
    folder.mkdir(exist_ok=True)
    backup = folder / ("pre_migration_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + ".json")
    with backup.open("x", encoding="utf-8") as stream:
        json.dump(before, stream, indent=2)
    print("Saved record snapshot:", backup)
    subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"], check=True)
    after = snapshot()
    for table, rows in before.items():
        current = {row["id"]: row for row in after[table]}
        for row in rows:
            assert row["id"] in current, f"Missing record in {table}"
            assert all(current[row["id"]].get(key) == value for key, value in row.items()), f"Modified record in {table}"
    print("Migration completed; all original records preserved:", {table: len(rows) for table, rows in before.items()})
    engine.dispose()


if __name__ == "__main__":
    main()
