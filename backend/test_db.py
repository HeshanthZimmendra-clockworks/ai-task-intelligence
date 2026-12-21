"""Manual read-only connection probe. Automated tests live in tests/."""


def main():
    from sqlalchemy import text
    from sqlalchemy.exc import SQLAlchemyError
    from app.db.database import engine
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print("PostgreSQL connection successful")
    except SQLAlchemyError as exc:
        print("PostgreSQL connection failed:", type(exc).__name__)
        raise SystemExit(1)
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
