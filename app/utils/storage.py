from pathlib import Path
from uuid import uuid4

import boto3
from fastapi import HTTPException, UploadFile, status

from app.core.config import settings


def _detect_image(data: bytes) -> tuple[str, str] | None:
    """Return (extension, content type) from the file's first bytes. The client's own claim is ignored."""
    if data.startswith(b"\xff\xd8\xff"):
        return "jpg", "image/jpeg"
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png", "image/png"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "webp", "image/webp"
    return None


def _save_local(data: bytes, key: str) -> str:
    path = Path(settings.UPLOAD_DIR) / key
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return f"/uploads/{key}"


def _save_s3(data: bytes, key: str, content_type: str) -> str:
    if not settings.S3_BUCKET or not settings.S3_REGION:
        raise RuntimeError("S3_BUCKET and S3_REGION must be set when STORAGE_MODE=s3")
    client = boto3.client(
        "s3",
        region_name=settings.S3_REGION,
        aws_access_key_id=settings.S3_ACCESS_KEY or None,
        aws_secret_access_key=settings.S3_SECRET_KEY or None,
    )
    client.put_object(Bucket=settings.S3_BUCKET, Key=key, Body=data, ContentType=content_type)
    return f"https://{settings.S3_BUCKET}.s3.{settings.S3_REGION}.amazonaws.com/{key}"


def save_image(file: UploadFile, folder: str | None = None) -> dict[str, str]:
    """Store an image under a generated name. `folder` must already be checked by the route."""
    limit = settings.MAX_UPLOAD_MB * 1024 * 1024
    data = file.file.read(limit + 1)
    if len(data) > limit:
        raise HTTPException(
            status.HTTP_413_CONTENT_TOO_LARGE, f"File is larger than {settings.MAX_UPLOAD_MB} MB"
        )
    image = _detect_image(data)
    if image is None:
        raise HTTPException(
            status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, "Only JPEG, PNG and WebP images are accepted"
        )

    extension, content_type = image
    key = f"{folder + '/' if folder else ''}{uuid4().hex}.{extension}"
    if settings.STORAGE_MODE == "s3":
        url = _save_s3(data, key, content_type)
    else:
        url = _save_local(data, key)
    return {"url": url, "storage": settings.STORAGE_MODE, "key": key}
