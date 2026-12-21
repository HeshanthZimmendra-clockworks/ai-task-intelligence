from datetime import datetime, timedelta, timezone
import jwt
from google.auth.exceptions import GoogleAuthError
from google.auth.transport import requests
from google.oauth2 import id_token
from app.core.config import settings


class GoogleUnavailableError(Exception):
    pass


def verify_google_token(token: str) -> dict:
    try:
        info = id_token.verify_oauth2_token(token, requests.Request(), settings.GOOGLE_CLIENT_ID)
    except ValueError as exc:
        raise ValueError("Invalid Google authentication token") from exc
    except GoogleAuthError as exc:
        raise GoogleUnavailableError() from exc
    if info.get("iss") not in ("accounts.google.com", "https://accounts.google.com"):
        raise ValueError("Invalid token issuer")
    if info.get("aud") != settings.GOOGLE_CLIENT_ID:
        raise ValueError("Invalid token audience")
    if info.get("email_verified") is not True:
        raise ValueError("Google email is not verified")
    if not info.get("sub") or not info.get("email"):
        raise ValueError("Missing Google identity")
    if len(info["sub"]) > 255 or len(info["email"]) > 255:
        raise ValueError("Invalid Google identity")
    return info


def create_access_token(user_id: int) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": str(user_id), "iat": now,
        "exp": now + timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)},
        settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_access_token(token: str) -> dict:
    return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM],
                      options={"require": ["exp", "iat", "sub"]})
