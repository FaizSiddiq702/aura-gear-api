from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.inquiry import Inquiry
from app.models.product import Product
from app.schemas.inquiry import InquiryCreate
from app.services import crud
from app.services.catalog_service import products_query


def create_inquiry(db: Session, payload: InquiryCreate) -> Inquiry:
    if payload.product_id is not None:
        # Same rules as the catalogue, so the form cannot be used to find unpublished products.
        if db.scalar(products_query().where(Product.id == payload.product_id)) is None:
            raise HTTPException(status_code=422, detail="Unknown product")
    return crud.create(db, Inquiry, payload)
