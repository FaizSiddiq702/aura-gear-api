from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.shared import RecordOut

InquiryType = Literal["sample", "bulk"]
InquiryStatus = Literal["new", "in_review", "quoted", "closed", "archived"]


class InquiryCreate(BaseModel):
    """What a visitor may send. Status and notes are set by admins only."""

    type: InquiryType
    company: str | None = Field(None, max_length=200)
    contact_name: str = Field(min_length=1, max_length=120)
    email: EmailStr = Field(max_length=200)
    phone: str | None = Field(None, max_length=50)
    product_id: int | None = None
    message: str | None = Field(None, max_length=5000)
    meta: dict | None = None


class InquiryReceipt(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: str


class InquiryUpdate(BaseModel):
    status: InquiryStatus | None = None
    notes: str | None = Field(None, max_length=5000)
    assigned_to: str | None = Field(None, max_length=120)


class InquiryOut(RecordOut):
    type: str
    status: str
    company: str | None
    contact_name: str
    email: str
    phone: str | None
    product_id: int | None
    message: str | None
    meta: dict | None
    notes: str | None
    assigned_to: str | None
