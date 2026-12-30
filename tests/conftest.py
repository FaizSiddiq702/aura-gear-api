import os
import tempfile

# Settings are read on import, so these lines come before any app import.
_tmp = tempfile.mkdtemp(prefix="auragear-tests-")
os.environ["DATABASE_URL"] = os.environ.get("TEST_DATABASE_URL", f"sqlite:///{_tmp}/test.db")
os.environ["JWT_SECRET"] = "only-for-tests-only-for-tests-only-for-tests"
os.environ["UPLOAD_DIR"] = f"{_tmp}/uploads"
os.environ["STORAGE_MODE"] = "local"
os.environ["MAX_UPLOAD_MB"] = "1"
os.environ["CORS_ORIGINS"] = '["https://shop.example"]'

import pytest  # noqa: E402
from alembic.config import Config  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import event  # noqa: E402

from alembic import command  # noqa: E402
from app.core.security import get_password_hash  # noqa: E402
from app.db.base import Base  # noqa: E402
from app.db.session import SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.models import AdminUser  # noqa: E402

API = "/api/v1"
ADMIN_EMAIL = "admin@example.com"
ADMIN_PASSWORD = "a-password-for-tests"
PASSWORD_HASH = get_password_hash(ADMIN_PASSWORD)

if engine.dialect.name == "sqlite":

    @event.listens_for(engine, "connect")
    def _enforce_foreign_keys(connection, _):
        connection.execute("PRAGMA foreign_keys=ON")


@pytest.fixture(scope="session", autouse=True)
def schema():
    """Build the tables with the real migrations, so the tests cover those too."""
    command.upgrade(Config("alembic.ini"), "head")


@pytest.fixture
def db():
    with SessionLocal() as session:
        yield session


@pytest.fixture(autouse=True)
def clean_tables(schema):
    yield
    with engine.begin() as connection:
        for table in reversed(Base.metadata.sorted_tables):
            connection.execute(table.delete())


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def admin_user(db):
    user = AdminUser(email=ADMIN_EMAIL, password_hash=PASSWORD_HASH, full_name="Test Admin")
    db.add(user)
    db.commit()
    return user


@pytest.fixture
def tokens(client, admin_user):
    response = client.post(f"{API}/admin/auth/login", json={"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD})
    return response.json()["data"]


@pytest.fixture
def admin(tokens):
    """A client that is signed in as an admin."""
    return TestClient(app, headers={"Authorization": f"Bearer {tokens['access_token']}"})


@pytest.fixture
def catalog(admin):
    """One visible category, subcategory and product, plus one draft product."""

    def create(path, **body):
        response = admin.post(f"{API}/admin/{path}", json=body)
        assert response.status_code == 201, response.text
        return response.json()["data"]["id"]

    category = create("categories", name="Gloves", slug="gloves")
    subcategory = create("subcategories", category_id=category, name="Winter", slug="winter")
    product = create(
        "products", subcategory_id=subcategory, name="Alpine Glove", slug="alpine-glove", status="active"
    )
    draft = create("products", subcategory_id=subcategory, name="Next Season", slug="next-season")
    return {"category": category, "subcategory": subcategory, "product": product, "draft": draft}
