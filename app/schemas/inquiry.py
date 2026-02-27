from pydantic import BaseModel, ConfigDict, EmailStr


class InquiryBase(BaseModel):
    type: str
    status: str = "new"
    company: str | None = None
    contact_name: str
    email: EmailStr
    phone: str | None = None
    message: str | None = None
    product_id: int | None = None
    meta: dict | None = None
    notes: str | None = None
    assigned_to: str | None = None


class InquiryCreate(BaseModel):
    type: str
    company: str | None = None
    contact_name: str
    email: EmailStr
    phone: str | None = None
    product_id: int | None = None
    message: str | None = None
    meta: dict | None = None


class InquiryUpdate(BaseModel):
    status: str | None = None
    notes: str | None = None
    assigned_to: str | None = None


class InquiryOut(InquiryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
