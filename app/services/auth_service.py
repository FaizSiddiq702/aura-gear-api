import jwt
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    get_password_hash,
    verify_password,
)
from app.models.admin_user import AdminUser

# Checked when the email is unknown, so both failures take about the same time.
_UNKNOWN_USER_HASH = get_password_hash("no such user")


def authenticate_admin(db: Session, email: str, password: str) -> AdminUser | None:
    user = db.scalar(select(AdminUser).where(AdminUser.email == email))
    password_ok = verify_password(password, user.password_hash if user else _UNKNOWN_USER_HASH)
    if user is None or not password_ok or not user.is_active:
        return None
    return user


def get_admin_from_token(db: Session, token: str, token_type: str) -> AdminUser | None:
    """Read the admin from the database each time, so disabling an account takes effect at once."""
    try:
        payload = decode_token(token)
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError):
        return None
    if payload["type"] != token_type:
        return None
    user = db.get(AdminUser, user_id)
    return user if user and user.is_active else None


def issue_tokens(user: AdminUser) -> dict[str, str]:
    return {
        "access_token": create_access_token(str(user.id)),
        "refresh_token": create_refresh_token(str(user.id)),
        "token_type": "bearer",
    }
