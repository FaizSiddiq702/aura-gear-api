from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut


class ContentBlockCreate(BaseModel):
    page_key: str = Field(max_length=80, min_length=1)
    block_key: str = Field(max_length=120, min_length=1)
    content: dict
    is_active: bool = True


class ContentBlockUpdate(BaseModel):
    page_key: str | None = Field(None, max_length=80)
    block_key: str | None = Field(None, max_length=120)
    content: dict | None = None
    is_active: bool | None = None


class ContentBlockOut(RecordOut):
    page_key: str
    block_key: str
    content: dict
    is_active: bool
