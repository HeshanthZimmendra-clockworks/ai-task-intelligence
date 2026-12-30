"""Password verification uses the standard library's PBKDF2 implementation."""
import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

import jwt

from app.core.config import settings

ITERATIONS = 600_000


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), ITERATIONS).hex()
    return f"pbkdf2_sha256${ITERATIONS}${salt}${digest}"


def verify_password(password: str, encoded: str) -> bool:
    try:
        algorithm, iterations, salt, expected = encoded.split("$")
        if algorithm != "pbkdf2_sha256" or int(iterations) != ITERATIONS:
            return False
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), int(iterations)).hex()
        return hmac.compare_digest(actual, expected)
    except (ValueError, TypeError):
        return False


def create_admin_token(admin) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": str(admin.id), "purpose": "admin", "version": admin.token_version,
        "iat": now, "exp": now + timedelta(minutes=30)}, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
