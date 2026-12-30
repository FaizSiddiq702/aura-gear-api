from fastapi import APIRouter, Depends, File, Query, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_admin, get_db, get_page
from app.models.category import Category
from app.models.category_image import CategoryImage
from app.models.content_block import ContentBlock
from app.models.gallery_image import GalleryImage
from app.models.inquiry import Inquiry
from app.models.product import Product
from app.models.product_image import ProductImage
from app.models.setting import Setting
from app.models.subcategory import Subcategory
from app.models.testimonial import Testimonial
from app.schemas.category import CategoryCreate, CategoryOut, CategoryUpdate
from app.schemas.category_image import CategoryImageCreate, CategoryImageOut, CategoryImageUpdate
from app.schemas.content_block import ContentBlockCreate, ContentBlockOut, ContentBlockUpdate
from app.schemas.gallery import GalleryImageCreate, GalleryImageOut, GalleryImageUpdate
from app.schemas.inquiry import InquiryOut, InquiryUpdate
from app.schemas.product import ProductCreate, ProductOut, ProductUpdate
from app.schemas.product_image import ProductImageCreate, ProductImageOut, ProductImageUpdate
from app.schemas.setting import SettingCreate, SettingOut, SettingUpdate
from app.schemas.shared import ApiResponse, Deleted, Page, api_response
from app.schemas.subcategory import SubcategoryCreate, SubcategoryOut, SubcategoryUpdate
from app.schemas.testimonial import TestimonialCreate, TestimonialOut, TestimonialUpdate
from app.services import crud
from app.utils.pagination import PageParams, paginate
from app.utils.storage import save_image

# Every route in this file needs a valid admin access token.
router = APIRouter(dependencies=[Depends(get_current_admin)])


@router.get("/categories", response_model=ApiResponse[Page[CategoryOut]])
def list_categories(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(paginate(db, select(Category).order_by(Category.sort_order, Category.id), params))


@router.post("/categories", response_model=ApiResponse[CategoryOut], status_code=201)
def create_category(payload: CategoryCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, Category, payload))


@router.put("/categories/{category_id}", response_model=ApiResponse[CategoryOut])
def update_category(category_id: int, payload: CategoryUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, Category, category_id, payload))


@router.delete("/categories/{category_id}", response_model=ApiResponse[Deleted])
def delete_category(category_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, Category, category_id))


@router.get("/subcategories", response_model=ApiResponse[Page[SubcategoryOut]])
def list_subcategories(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(
        paginate(db, select(Subcategory).order_by(Subcategory.sort_order, Subcategory.id), params)
    )


@router.post("/subcategories", response_model=ApiResponse[SubcategoryOut], status_code=201)
def create_subcategory(payload: SubcategoryCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, Subcategory, payload))


@router.put("/subcategories/{subcategory_id}", response_model=ApiResponse[SubcategoryOut])
def update_subcategory(subcategory_id: int, payload: SubcategoryUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, Subcategory, subcategory_id, payload))


@router.delete("/subcategories/{subcategory_id}", response_model=ApiResponse[Deleted])
def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, Subcategory, subcategory_id))


@router.get("/products", response_model=ApiResponse[Page[ProductOut]])
def list_products(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(
        paginate(db, select(Product).order_by(Product.created_at.desc(), Product.id.desc()), params)
    )


@router.post("/products", response_model=ApiResponse[ProductOut], status_code=201)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, Product, payload))


@router.put("/products/{product_id}", response_model=ApiResponse[ProductOut])
def update_product(product_id: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, Product, product_id, payload))


@router.delete("/products/{product_id}", response_model=ApiResponse[Deleted])
def delete_product(product_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, Product, product_id))


@router.get("/product-images", response_model=ApiResponse[Page[ProductImageOut]])
def list_product_images(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(
        paginate(db, select(ProductImage).order_by(ProductImage.sort_order, ProductImage.id), params)
    )


@router.post("/product-images", response_model=ApiResponse[ProductImageOut], status_code=201)
def create_product_image(payload: ProductImageCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, ProductImage, payload))


@router.put("/product-images/{product_image_id}", response_model=ApiResponse[ProductImageOut])
def update_product_image(product_image_id: int, payload: ProductImageUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, ProductImage, product_image_id, payload))


@router.delete("/product-images/{product_image_id}", response_model=ApiResponse[Deleted])
def delete_product_image(product_image_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, ProductImage, product_image_id))


@router.get("/category-images", response_model=ApiResponse[Page[CategoryImageOut]])
def list_category_images(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(
        paginate(db, select(CategoryImage).order_by(CategoryImage.sort_order, CategoryImage.id), params)
    )


@router.post("/category-images", response_model=ApiResponse[CategoryImageOut], status_code=201)
def create_category_image(payload: CategoryImageCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, CategoryImage, payload))


@router.put("/category-images/{category_image_id}", response_model=ApiResponse[CategoryImageOut])
def update_category_image(
    category_image_id: int, payload: CategoryImageUpdate, db: Session = Depends(get_db)
):
    return api_response(crud.update(db, CategoryImage, category_image_id, payload))


@router.delete("/category-images/{category_image_id}", response_model=ApiResponse[Deleted])
def delete_category_image(category_image_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, CategoryImage, category_image_id))


@router.get("/testimonials", response_model=ApiResponse[Page[TestimonialOut]])
def list_testimonials(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(paginate(db, select(Testimonial).order_by(Testimonial.id), params))


@router.post("/testimonials", response_model=ApiResponse[TestimonialOut], status_code=201)
def create_testimonial(payload: TestimonialCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, Testimonial, payload))


@router.put("/testimonials/{testimonial_id}", response_model=ApiResponse[TestimonialOut])
def update_testimonial(testimonial_id: int, payload: TestimonialUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, Testimonial, testimonial_id, payload))


@router.delete("/testimonials/{testimonial_id}", response_model=ApiResponse[Deleted])
def delete_testimonial(testimonial_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, Testimonial, testimonial_id))


@router.get("/gallery-images", response_model=ApiResponse[Page[GalleryImageOut]])
def list_gallery_images(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(
        paginate(db, select(GalleryImage).order_by(GalleryImage.sort_order, GalleryImage.id), params)
    )


@router.post("/gallery-images", response_model=ApiResponse[GalleryImageOut], status_code=201)
def create_gallery_image(payload: GalleryImageCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, GalleryImage, payload))


@router.put("/gallery-images/{gallery_image_id}", response_model=ApiResponse[GalleryImageOut])
def update_gallery_image(gallery_image_id: int, payload: GalleryImageUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, GalleryImage, gallery_image_id, payload))


@router.delete("/gallery-images/{gallery_image_id}", response_model=ApiResponse[Deleted])
def delete_gallery_image(gallery_image_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, GalleryImage, gallery_image_id))


@router.get("/content-blocks", response_model=ApiResponse[Page[ContentBlockOut]])
def list_content_blocks(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(
        paginate(db, select(ContentBlock).order_by(ContentBlock.page_key, ContentBlock.id), params)
    )


@router.post("/content-blocks", response_model=ApiResponse[ContentBlockOut], status_code=201)
def create_content_block(payload: ContentBlockCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, ContentBlock, payload))


@router.put("/content-blocks/{content_block_id}", response_model=ApiResponse[ContentBlockOut])
def update_content_block(content_block_id: int, payload: ContentBlockUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, ContentBlock, content_block_id, payload))


@router.delete("/content-blocks/{content_block_id}", response_model=ApiResponse[Deleted])
def delete_content_block(content_block_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, ContentBlock, content_block_id))


@router.get("/settings", response_model=ApiResponse[Page[SettingOut]])
def list_settings(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    return api_response(paginate(db, select(Setting).order_by(Setting.key), params))


@router.post("/settings", response_model=ApiResponse[SettingOut], status_code=201)
def create_setting(payload: SettingCreate, db: Session = Depends(get_db)):
    return api_response(crud.create(db, Setting, payload))


@router.put("/settings/{setting_id}", response_model=ApiResponse[SettingOut])
def update_setting(setting_id: int, payload: SettingUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, Setting, setting_id, payload))


@router.delete("/settings/{setting_id}", response_model=ApiResponse[Deleted])
def delete_setting(setting_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, Setting, setting_id))


@router.get("/inquiries", response_model=ApiResponse[Page[InquiryOut]])
def list_inquiries(params: PageParams = Depends(get_page), db: Session = Depends(get_db)):
    query = select(Inquiry).order_by(Inquiry.created_at.desc(), Inquiry.id.desc())
    return api_response(paginate(db, query, params))


@router.get("/inquiries/{inquiry_id}", response_model=ApiResponse[InquiryOut])
def get_inquiry(inquiry_id: int, db: Session = Depends(get_db)):
    return api_response(crud.get_or_404(db, Inquiry, inquiry_id))


@router.put("/inquiries/{inquiry_id}", response_model=ApiResponse[InquiryOut])
def update_inquiry(inquiry_id: int, payload: InquiryUpdate, db: Session = Depends(get_db)):
    return api_response(crud.update(db, Inquiry, inquiry_id, payload))


@router.delete("/inquiries/{inquiry_id}", response_model=ApiResponse[Deleted])
def delete_inquiry(inquiry_id: int, db: Session = Depends(get_db)):
    return api_response(crud.delete(db, Inquiry, inquiry_id))


@router.post("/media/upload", status_code=201)
def upload_media(
    file: UploadFile = File(...),
    folder: str | None = Query(None, pattern=r"^[a-z0-9_-]{1,40}$"),
):
    return api_response(save_image(file, folder))
