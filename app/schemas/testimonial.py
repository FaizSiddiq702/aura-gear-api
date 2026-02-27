from pydantic import BaseModel, ConfigDict


class TestimonialBase(BaseModel):
    client_name: str
    company: str | None = None
    quote: str
    is_active: bool = True


class TestimonialCreate(TestimonialBase):
    pass


class TestimonialUpdate(BaseModel):
    client_name: str | None = None
    company: str | None = None
    quote: str | None = None
    is_active: bool | None = None


class TestimonialOut(TestimonialBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
