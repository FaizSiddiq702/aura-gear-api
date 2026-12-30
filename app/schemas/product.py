from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut
from app.schemas.types import Slug

ProductStatus = Literal["draft", "active", "archived"]


class ProductCreate(BaseModel):
    subcategory_id: int
    name: str = Field(max_length=200, min_length=1)
    slug: Slug
    short_desc: str | None = Field(None, max_length=500)
    long_desc: str | None = Field(None, max_length=10000)
    status: ProductStatus = "draft"


class ProductUpdate(BaseModel):
    subcategory_id: int | None = None
    name: str | None = Field(None, max_length=200)
    slug: Slug | None = None
    short_desc: str | None = Field(None, max_length=500)
    long_desc: str | None = Field(None, max_length=10000)
    status: ProductStatus | None = None


class ProductOut(RecordOut):
    subcategory_id: int
    name: str
    slug: str
    short_desc: str | None
    long_desc: str | None
    status: str
