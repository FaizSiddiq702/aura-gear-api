from pydantic import BaseModel, ConfigDict


class ContentBlockBase(BaseModel):
    page_key: str
    block_key: str
    content: dict
    is_active: bool = True


class ContentBlockCreate(ContentBlockBase):
    pass


class ContentBlockUpdate(BaseModel):
    page_key: str | None = None
    block_key: str | None = None
    content: dict | None = None
    is_active: bool | None = None


class ContentBlockOut(ContentBlockBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
