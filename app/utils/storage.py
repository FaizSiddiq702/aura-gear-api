from __future__ import annotations

import os
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import settings


def _local_upload(file: UploadFile, folder: str | None = None) -> dict:
    base_dir = settings.UPLOAD_DIR
    if folder:
        base_dir = os.path.join(base_dir, folder)
    os.makedirs(base_dir, exist_ok=True)
    filename = f"{uuid4().hex}-{file.filename}"
    path = os.path.join(base_dir, filename)
    with open(path, "wb") as out_file:
        out_file.write(file.file.read())
    url_path = path.replace(settings.UPLOAD_DIR, "").lstrip("/")
    return {
        "url": f"/uploads/{url_path}",
        "storage": "local",
        "key": url_path,
    }


def _cloud_upload(file: UploadFile, folder: str | None = None) -> dict:
    try:
        import boto3
    except ImportError as exc:  # pragma: no cover - optional dependency
        raise RuntimeError("boto3 is required for cloud uploads") from exc

    if not settings.S3_BUCKET or not settings.S3_REGION:
        raise RuntimeError("S3_BUCKET and S3_REGION must be configured for cloud uploads")

    session = boto3.session.Session(
        aws_access_key_id=settings.S3_ACCESS_KEY,
        aws_secret_access_key=settings.S3_SECRET_KEY,
        region_name=settings.S3_REGION,
    )
    client = session.client("s3")
    filename = f"{uuid4().hex}-{file.filename}"
    key = f"{folder.strip('/') + '/' if folder else ''}{filename}"
    client.upload_fileobj(
        file.file,
        settings.S3_BUCKET,
        key,
        ExtraArgs={"ACL": "public-read", "ContentType": file.content_type or "application/octet-stream"},
    )
    url = f"https://{settings.S3_BUCKET}.s3.{settings.S3_REGION}.amazonaws.com/{key}"
    return {"url": url, "storage": "cloud", "key": key}


def save_upload(file: UploadFile, folder: str | None = None) -> dict:
    if settings.STORAGE_MODE == "cloud":
        return _cloud_upload(file, folder)
    return _local_upload(file, folder)