
from app.db.db import test_database_connection


if __name__ == "__main__":

    is_connected = test_database_connection()

    if is_connected:
        print("PostgreSQL connection successful!")

    else:
        print("PostgreSQL connection failed!")
