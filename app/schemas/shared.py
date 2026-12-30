from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class ApiError(BaseModel):
    code: str
    message: str
    details: dict[str, Any] | None = None


class ApiResponse[T](BaseModel):
    success: bool
    data: T | None = None
    error: ApiError | None = None


class Items[T](BaseModel):
    items: list[T]


class Page[T](Items[T]):
    page: int
    page_size: int
    total: int


class Deleted(BaseModel):
    deleted: bool


class RecordOut(BaseModel):
    """Fields that every stored record has."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


def api_response(data: Any) -> dict[str, Any]:
    return {"success": True, "data": data, "error": None}


def api_error(code: str, message: str, details: dict[str, Any] | None = None) -> dict[str, Any]:
    return {"success": False, "data": None, "error": {"code": code, "message": message, "details": details}}
