from sqlalchemy.orm import Session

from app.models.inquiry import Inquiry
from app.schemas.inquiry import InquiryCreate


def create_inquiry(db: Session, payload: InquiryCreate) -> Inquiry:
    inquiry = Inquiry(**payload.model_dump())
    db.add(inquiry)
    db.commit()
    db.refresh(inquiry)
    return inquiry
