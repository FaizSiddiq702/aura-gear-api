from pydantic import BaseModel, ConfigDict


class ProductImageBase(BaseModel):
    product_id: int
    url: str
    sort_order: int = 0


class ProductImageCreate(ProductImageBase):
    pass


class ProductImageUpdate(BaseModel):
    product_id: int | None = None
    url: str | None = None
    sort_order: int | None = None


class ProductImageOut(ProductImageBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
