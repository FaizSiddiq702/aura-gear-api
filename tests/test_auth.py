from datetime import UTC, datetime, timedelta

import jwt
import pytest

from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from tests.conftest import ADMIN_EMAIL, ADMIN_PASSWORD, API

ME = f"{API}/admin/categories"


def login(client, email=ADMIN_EMAIL, password=ADMIN_PASSWORD):
    return client.post(f"{API}/admin/auth/login", json={"email": email, "password": password})


def bearer(token):
    return {"Authorization": f"Bearer {token}"}


def test_login_gives_a_working_token(client, tokens):
    assert client.get(ME, headers=bearer(tokens["access_token"])).status_code == 200


@pytest.mark.parametrize(
    ("email", "password"),
    [(ADMIN_EMAIL, "wrong"), ("nobody@example.com", ADMIN_PASSWORD), (ADMIN_EMAIL, "x" * 100)],
)
def test_bad_credentials_get_the_same_answer(client, admin_user, email, password):
    response = login(client, email, password)
    assert response.status_code == 401
    assert response.json()["error"]["message"] == "Invalid credentials"


def test_disabled_admin_cannot_log_in(client, db, admin_user):
    admin_user.is_active = False
    db.commit()
    assert login(client).status_code == 401


def test_disabling_an_admin_stops_tokens_already_issued(client, db, admin_user, tokens):
    admin_user.is_active = False
    db.commit()
    assert client.get(ME, headers=bearer(tokens["access_token"])).status_code == 401
    refresh = client.post(f"{API}/admin/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert refresh.status_code == 401


def test_refresh_gives_a_new_access_token(client, tokens):
    response = client.post(f"{API}/admin/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert response.status_code == 200
    assert client.get(ME, headers=bearer(response.json()["data"]["access_token"])).status_code == 200


def test_token_types_are_not_interchangeable(client, tokens):
    assert client.get(ME, headers=bearer(tokens["refresh_token"])).status_code == 401
    response = client.post(f"{API}/admin/auth/refresh", json={"refresh_token": tokens["access_token"]})
    assert response.status_code == 401


def test_expired_and_forged_tokens_are_refused(client, admin_user):
    now = datetime.now(UTC)
    claims = {"sub": str(admin_user.id), "type": "access"}
    expired = jwt.encode({**claims, "exp": now - timedelta(seconds=1)}, settings.JWT_SECRET, "HS256")
    forged = jwt.encode({**claims, "exp": now + timedelta(hours=1)}, "x" * 40, "HS256")
    no_expiry = jwt.encode(claims, settings.JWT_SECRET, "HS256")
    for token in (expired, forged, no_expiry, "not-a-token"):
        assert client.get(ME, headers=bearer(token)).status_code == 401


def test_every_admin_route_needs_a_token(client):
    schema = client.get("/openapi.json").json()
    checked = 0
    for path, methods in schema["paths"].items():
        if not path.startswith(f"{API}/admin/") or "/auth/" in path:
            continue
        for method in methods:
            url = path.replace("{", "").replace("}", "")
            assert client.request(method, url).status_code == 401, f"{method} {path}"
            checked += 1
    assert checked >= 40


def test_password_longer_than_bcrypt_reads_is_refused():
    with pytest.raises(ValueError):
        get_password_hash("x" * 73)
    assert not verify_password("x" * 73, get_password_hash("x" * 72))
