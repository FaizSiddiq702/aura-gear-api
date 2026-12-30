from pathlib import Path

import pytest

from app.core.config import settings
from app.utils import storage
from tests.conftest import API

URL = f"{API}/admin/media/upload"
PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 20


def upload(admin, data=PNG, name="glove.png", **params):
    return admin.post(URL, params=params, files={"file": (name, data, "image/png")})


def test_uploaded_image_can_be_fetched(admin, client):
    data = upload(admin, folder="categories").json()["data"]
    assert data["url"].startswith("/uploads/categories/") and data["url"].endswith(".png")
    assert client.get(data["url"]).content == PNG


@pytest.mark.parametrize("folder", ["../outside", "/etc", "a/b", ".."])
def test_folder_cannot_leave_the_upload_directory(admin, folder):
    assert upload(admin, folder=folder).status_code == 422


def test_client_file_name_is_not_used(admin):
    key = upload(admin, name="../../evil.html").json()["data"]["key"]
    assert "evil" not in key
    assert (Path(settings.UPLOAD_DIR) / key).is_file()


def test_type_is_read_from_the_content(admin):
    assert upload(admin, data=b"<script>alert(1)</script>").status_code == 415


def test_large_file_is_refused(admin):
    assert upload(admin, data=PNG + b"0" * 1024 * 1024).status_code == 413


def test_s3_mode_uploads_to_the_bucket(admin, monkeypatch):
    calls = []

    class FakeS3:
        def put_object(self, **kwargs):
            calls.append(kwargs)

    monkeypatch.setattr(storage.boto3, "client", lambda *args, **kwargs: FakeS3())
    for name, value in {"STORAGE_MODE": "s3", "S3_BUCKET": "gear", "S3_REGION": "me-south-1"}.items():
        monkeypatch.setattr(settings, name, value)

    data = upload(admin, folder="gallery").json()["data"]
    assert data["url"] == f"https://gear.s3.me-south-1.amazonaws.com/{data['key']}"
    assert (calls[0]["Key"], calls[0]["ContentType"], calls[0]["Body"]) == (data["key"], "image/png", PNG)
