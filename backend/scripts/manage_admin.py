"""Create or reset a DB administrator using an interactive, hidden password prompt."""
import argparse
from getpass import getpass
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.admin_security import hash_password
from app.db.database import SessionLocal
from app.models import Admin


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("email")
    parser.add_argument("--reset-password", action="store_true", help="Reset an existing admin password and revoke their sessions")
    args = parser.parse_args()
    email = args.email.strip().lower()
    if len(email) > 255 or "@" not in email:
        parser.error("Provide a valid admin email")
    with SessionLocal() as db:
        admin = db.query(Admin).filter(Admin.email == email).with_for_update().first()
        if admin is not None and not args.reset_password:
            parser.error("Administrator already exists; use --reset-password to reset")
        if admin is None and args.reset_password:
            parser.error("Administrator does not exist")
        password = getpass("Admin password (at least 12 characters): ")
        if not 12 <= len(password) <= 1024:
            parser.error("Password must contain 12 to 1024 characters")
        if password != getpass("Confirm password: "):
            parser.error("Passwords do not match")
        if admin is None:
            admin = Admin(email=email, password_hash=hash_password(password))
            db.add(admin)
        else:
            admin.password_hash = hash_password(password)
            admin.token_version += 1
            admin.failed_attempts = 0
            admin.locked_until = None
        db.commit()
    print("Administrator saved. Sign in at /admin/login.")


if __name__ == "__main__":
    main()
