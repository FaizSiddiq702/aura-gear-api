from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut


class GalleryImageCreate(BaseModel):
    url: str = Field(max_length=500, min_length=1)
    caption: str | None = Field(None, max_length=200)
    sort_order: int = 0
    is_active: bool = True


class GalleryImageUpdate(BaseModel):
    url: str | None = Field(None, max_length=500)
    caption: str | None = Field(None, max_length=200)
    sort_order: int | None = None
    is_active: bool | None = None


class GalleryImageOut(RecordOut):
    url: str
    caption: str | None
    sort_order: int
    is_active: bool
