from pydantic import BaseModel, ConfigDict


class CategoryImageBase(BaseModel):
    category_id: int
    url: str
    variant: str = "primary"
    sort_order: int = 0


class CategoryImageCreate(CategoryImageBase):
    pass


class CategoryImageUpdate(BaseModel):
    category_id: int | None = None
    url: str | None = None
    variant: str | None = None
    sort_order: int | None = None


class CategoryImageOut(CategoryImageBase):
    id: int

    model_config = ConfigDict(from_attributes=True)