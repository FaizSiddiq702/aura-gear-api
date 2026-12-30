import pytest
from alembic.config import Config
from pydantic import ValidationError

from alembic import command
from app.core.config import Settings
from app.models import AdminUser, Setting
from scripts import seed
from tests.conftest import API


def test_health(client):
    response = client.get(f"{API}/health")
    assert response.status_code == 200
    assert response.json()["data"]["status"] == "ok"


def test_errors_use_the_response_envelope(client):
    missing = client.get(f"{API}/catalog/products/none")
    assert missing.json() == {
        "success": False,
        "data": None,
        "error": {"code": "NOT_FOUND", "message": "Product not found", "details": None},
    }


def test_validation_errors_do_not_repeat_the_input(client):
    response = client.post(f"{API}/admin/auth/login", json={"email": 1, "password": ["hunter2"]})
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"
    assert "hunter2" not in response.text


def test_only_listed_origins_may_call_the_api(client):
    for origin, allowed in (("https://shop.example", "https://shop.example"), ("https://evil.example", None)):
        response = client.get(f"{API}/health", headers={"Origin": origin})
        assert response.headers.get("access-control-allow-origin") == allowed


@pytest.mark.parametrize("secret", ["", "change-me"])
def test_app_refuses_a_weak_jwt_secret(secret):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, JWT_SECRET=secret)


def test_models_and_migrations_match():
    command.check(Config("alembic.ini"))


def test_public_pages_show_only_active_content(client, admin):
    for active in (True, False):
        body = {"client_name": f"Client {active}", "quote": "Good", "is_active": active}
        admin.post(f"{API}/admin/testimonials", json=body)
        admin.post(f"{API}/admin/gallery-images", json={"url": f"/{active}.jpg", "is_active": active})
        block = {"page_key": "home", "block_key": str(active), "content": {}, "is_active": active}
        admin.post(f"{API}/admin/content-blocks", json=block)
    for path in ("testimonials", "gallery", "content/blocks?pages=home,about"):
        assert len(client.get(f"{API}/{path}").json()["data"]["items"]) == 1, path


def test_seed_can_run_twice(db, monkeypatch):
    monkeypatch.setenv("ADMIN_EMAIL", "first@example.com")
    monkeypatch.setenv("ADMIN_PASSWORD", "a-long-enough-password")
    seed.main()
    seed.main()
    assert db.query(AdminUser).count() == 1
    assert db.query(Setting).count() == 2


def test_seed_refuses_a_short_password(monkeypatch):
    monkeypatch.setenv("ADMIN_EMAIL", "first@example.com")
    monkeypatch.setenv("ADMIN_PASSWORD", "short")
    with pytest.raises(SystemExit):
        seed.main()
