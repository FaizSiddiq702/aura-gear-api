from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut


class CategoryImageCreate(BaseModel):
    category_id: int
    url: str = Field(max_length=500, min_length=1)
    variant: str = Field("primary", max_length=50)
    sort_order: int = 0


class CategoryImageUpdate(BaseModel):
    category_id: int | None = None
    url: str | None = Field(None, max_length=500)
    variant: str | None = Field(None, max_length=50)
    sort_order: int | None = None


class CategoryImageOut(RecordOut):
    category_id: int
    url: str
    variant: str
    sort_order: int
