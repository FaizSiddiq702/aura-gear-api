from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.content_block import ContentBlock
from app.models.gallery_image import GalleryImage
from app.models.testimonial import Testimonial
from app.schemas.inquiry import InquiryCreate
from app.schemas.shared import api_response
from app.services.catalog_service import get_product, list_categories, list_products, list_subcategories
from app.services.inquiry_service import create_inquiry

router = APIRouter()


def _serialize(item):
    data = item.__dict__.copy()
    data.pop("_sa_instance_state", None)
    return data


@router.get("/health")
def health():
    return api_response({"status": "ok"})


@router.get("/catalog/categories")
def catalog_categories(
    page: int = 1,
    page_size: int = Query(20, le=100),
    db: Session = Depends(get_db),
):
    items, total = list_categories(db, page, page_size)
    data = {
        "items": [_serialize(item) for item in items],
        "page": page,
        "page_size": page_size,
        "total": total,
    }
    return api_response(data)


@router.get("/catalog/categories/{slug}/subcategories")
def catalog_subcategories(slug: str, db: Session = Depends(get_db)):
    items = list_subcategories(db, slug)
    return api_response({"items": [_serialize(item) for item in items]})


@router.get("/catalog/products")
def catalog_products(
    page: int = 1,
    page_size: int = Query(20, le=100),
    category: str | None = None,
    subcategory: str | None = None,
    db: Session = Depends(get_db),
):
    items, total = list_products(db, page, page_size, category, subcategory)
    data = {
        "items": [_serialize(item) for item in items],
        "page": page,
        "page_size": page_size,
        "total": total,
    }
    return api_response(data)


@router.get("/catalog/products/{slug}")
def catalog_product_detail(slug: str, db: Session = Depends(get_db)):
    product = get_product(db, slug)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return api_response(_serialize(product))


@router.get("/content/blocks")
def content_blocks(pages: str, db: Session = Depends(get_db)):
    page_list = [page.strip() for page in pages.split(",") if page.strip()]
    items = (
        db.query(ContentBlock)
        .filter(ContentBlock.page_key.in_(page_list), ContentBlock.is_active.is_(True))
        .all()
    )
    return api_response({"items": [_serialize(item) for item in items]})


@router.get("/testimonials")
def testimonials(db: Session = Depends(get_db)):
    items = db.query(Testimonial).filter(Testimonial.is_active.is_(True)).all()
    return api_response({"items": [_serialize(item) for item in items]})


@router.get("/gallery")
def gallery(db: Session = Depends(get_db)):
    items = db.query(GalleryImage).filter(GalleryImage.is_active.is_(True)).all()
    return api_response({"items": [_serialize(item) for item in items]})


@router.post("/inquiries")
def create_inquiry_route(payload: InquiryCreate, db: Session = Depends(get_db)):
    inquiry = create_inquiry(db, payload)
    return api_response({"id": inquiry.id, "status": inquiry.status})
