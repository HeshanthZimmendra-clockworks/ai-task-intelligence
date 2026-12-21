"""Manual read-only schema probe; importing this file never connects to a DB."""


def main():
    from sqlalchemy import inspect
    from sqlalchemy.orm import configure_mappers
    from app.db.database import engine
    from app.db.base import Base
    configure_mappers()
    print("Registered tables:", sorted(Base.metadata.tables))
    try:
        with engine.connect() as connection:
            existing = {"public." + table for table in inspect(connection).get_table_names(schema="public")}
        missing = set(Base.metadata.tables) - existing
        print("Missing tables:", sorted(missing))
        if missing:
            raise SystemExit(1)
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
