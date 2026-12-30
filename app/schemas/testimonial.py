from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut


class TestimonialCreate(BaseModel):
    client_name: str = Field(max_length=120, min_length=1)
    company: str | None = Field(None, max_length=120)
    quote: str = Field(max_length=5000, min_length=1)
    is_active: bool = True


class TestimonialUpdate(BaseModel):
    client_name: str | None = Field(None, max_length=120)
    company: str | None = Field(None, max_length=120)
    quote: str | None = Field(None, max_length=5000)
    is_active: bool | None = None


class TestimonialOut(RecordOut):
    client_name: str
    company: str | None
    quote: str
    is_active: bool
