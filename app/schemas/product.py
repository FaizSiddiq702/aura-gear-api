from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    subcategory_id: int
    name: str
    slug: str
    short_desc: str | None = None
    long_desc: str | None = None
    status: str = "draft"


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    subcategory_id: int | None = None
    name: str | None = None
    slug: str | None = None
    short_desc: str | None = None
    long_desc: str | None = None
    status: str | None = None


class ProductOut(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
