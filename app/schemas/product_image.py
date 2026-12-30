from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut


class ProductImageCreate(BaseModel):
    product_id: int
    url: str = Field(max_length=500, min_length=1)
    sort_order: int = 0


class ProductImageUpdate(BaseModel):
    product_id: int | None = None
    url: str | None = Field(None, max_length=500)
    sort_order: int | None = None


class ProductImageOut(RecordOut):
    product_id: int
    url: str
    sort_order: int
