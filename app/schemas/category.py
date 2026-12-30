from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut
from app.schemas.types import Slug


class CategoryCreate(BaseModel):
    name: str = Field(max_length=120, min_length=1)
    slug: Slug
    sort_order: int = 0
    is_active: bool = True


class CategoryUpdate(BaseModel):
    name: str | None = Field(None, max_length=120)
    slug: Slug | None = None
    sort_order: int | None = None
    is_active: bool | None = None


class CategoryOut(RecordOut):
    name: str
    slug: str
    sort_order: int
    is_active: bool
