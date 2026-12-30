from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_page
from app.models.content_block import ContentBlock
from app.models.gallery_image import GalleryImage
from app.models.testimonial import Testimonial
from app.schemas.category import CategoryOut
from app.schemas.content_block import ContentBlockOut
from app.schemas.gallery import GalleryImageOut
from app.schemas.inquiry import InquiryCreate, InquiryReceipt
from app.schemas.product import ProductOut
from app.schemas.shared import ApiResponse, Items, Page, api_response
from app.schemas.subcategory import SubcategoryOut
from app.schemas.testimonial import TestimonialOut
from app.services.catalog_service import categories_query, get_product, list_subcategories, products_query
from app.services.inquiry_service import create_inquiry
from app.utils.pagination import PageParams, paginate

router = APIRouter()


@router.get("/health")
def health():
    return api_response({"status": "ok"})


@router.get("/catalog/categories", response_model=ApiResponse[Page[CategoryOut]])
def catalog_categories(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(paginate(db, categories_query(), params))


@router.get("/catalog/categories/{slug}/subcategories", response_model=ApiResponse[Items[SubcategoryOut]])
def catalog_subcategories(slug: str, db: Session = Depends(get_db)):
    return api_response({"items": list_subcategories(db, slug)})


@router.get("/catalog/products", response_model=ApiResponse[Page[ProductOut]])
def catalog_products(
    category: str | None = None,
    subcategory: str | None = None,
    q: str | None = Query(None, max_length=100),
    params: PageParams = Depends(get_page),
    db: Session = Depends(get_db),
):
    return api_response(paginate(db, products_query(category, subcategory, q), params))


@router.get("/catalog/products/{slug}", response_model=ApiResponse[ProductOut])
def catalog_product_detail(slug: str, db: Session = Depends(get_db)):
    product = get_product(db, slug)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return api_response(product)


@router.get("/content/blocks", response_model=ApiResponse[Items[ContentBlockOut]])
def content_blocks(pages: str, db: Session = Depends(get_db)):
    page_keys = [page.strip() for page in pages.split(",") if page.strip()]
    query = select(ContentBlock).where(ContentBlock.page_key.in_(page_keys), ContentBlock.is_active)
    return api_response({"items": db.scalars(query.order_by(ContentBlock.id)).all()})


@router.get("/testimonials", response_model=ApiResponse[Items[TestimonialOut]])
def testimonials(db: Session = Depends(get_db)):
    query = select(Testimonial).where(Testimonial.is_active).order_by(Testimonial.id)
    return api_response({"items": db.scalars(query).all()})


@router.get("/gallery", response_model=ApiResponse[Items[GalleryImageOut]])
def gallery(db: Session = Depends(get_db)):
    query = select(GalleryImage).where(GalleryImage.is_active)
    return api_response({"items": db.scalars(query.order_by(GalleryImage.sort_order, GalleryImage.id)).all()})


@router.post("/inquiries", response_model=ApiResponse[InquiryReceipt], status_code=201)
def create_inquiry_route(payload: InquiryCreate, db: Session = Depends(get_db)):
    return api_response(create_inquiry(db, payload))
