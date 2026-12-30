from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut
from app.schemas.types import Slug


class SubcategoryCreate(BaseModel):
    category_id: int
    name: str = Field(max_length=120, min_length=1)
    slug: Slug
    sort_order: int = 0
    is_active: bool = True


class SubcategoryUpdate(BaseModel):
    category_id: int | None = None
    name: str | None = Field(None, max_length=120)
    slug: Slug | None = None
    sort_order: int | None = None
    is_active: bool | None = None


class SubcategoryOut(RecordOut):
    category_id: int
    name: str
    slug: str
    sort_order: int
    is_active: bool
