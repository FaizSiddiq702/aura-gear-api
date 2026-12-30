"""Create the first admin and the default brand settings. Safe to run more than once.

ADMIN_EMAIL=you@example.com ADMIN_PASSWORD=... python -m scripts.seed
"""

import os
import sys

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.constants import BRAND, THEME_TOKENS
from app.core.security import get_password_hash
from app.db.session import SessionLocal
from app.models.admin_user import AdminUser
from app.models.setting import Setting

MIN_PASSWORD_LENGTH = 12


def seed_admin(db: Session, email: str, password: str) -> None:
    if db.scalar(select(AdminUser).where(AdminUser.email == email)):
        return
    db.add(AdminUser(email=email, password_hash=get_password_hash(password), full_name="Admin"))


def seed_settings(db: Session) -> None:
    for key, value in {"brand": BRAND, "theme": THEME_TOKENS}.items():
        if not db.scalar(select(Setting).where(Setting.key == key)):
            db.add(Setting(key=key, value=value))


def main() -> None:
    email = os.environ.get("ADMIN_EMAIL", "")
    password = os.environ.get("ADMIN_PASSWORD", "")
    if not email or len(password) < MIN_PASSWORD_LENGTH:
        sys.exit(f"Set ADMIN_EMAIL and an ADMIN_PASSWORD of at least {MIN_PASSWORD_LENGTH} characters")
    with SessionLocal() as db:
        seed_admin(db, email, password)
        seed_settings(db)
        db.commit()


if __name__ == "__main__":
    main()
