from pydantic import BaseModel, ConfigDict


class GalleryImageBase(BaseModel):
    url: str
    caption: str | None = None
    sort_order: int = 0
    is_active: bool = True


class GalleryImageCreate(GalleryImageBase):
    pass


class GalleryImageUpdate(BaseModel):
    url: str | None = None
    caption: str | None = None
    sort_order: int | None = None
    is_active: bool | None = None


class GalleryImageOut(GalleryImageBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
