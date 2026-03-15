from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_current_admin, get_db
from app.models.category import Category
from app.models.subcategory import Subcategory
from app.models.category_image import CategoryImage
from app.models.product import Product
from app.models.product_image import ProductImage
from app.models.testimonial import Testimonial
from app.models.gallery_image import GalleryImage
from app.models.content_block import ContentBlock
from app.models.inquiry import Inquiry
from app.models.setting import Setting
from app.schemas.category import CategoryCreate, CategoryUpdate
from app.schemas.subcategory import SubcategoryCreate, SubcategoryUpdate
from app.schemas.category_image import CategoryImageCreate, CategoryImageUpdate
from app.schemas.product import ProductCreate, ProductUpdate
from app.schemas.product_image import ProductImageCreate, ProductImageUpdate
from app.schemas.testimonial import TestimonialCreate, TestimonialUpdate
from app.schemas.gallery import GalleryImageCreate, GalleryImageUpdate
from app.schemas.content_block import ContentBlockCreate, ContentBlockUpdate
from app.schemas.inquiry import InquiryUpdate
from app.schemas.setting import SettingCreate, SettingUpdate
from app.schemas.shared import api_response
from app.utils.pagination import paginate
from app.utils.storage import save_upload

router = APIRouter(dependencies=[Depends(get_current_admin)])


def _serialize_item(item):
    data = item.__dict__.copy()
    data.pop("_sa_instance_state", None)
    return data


def _serialize(items):
    return [_serialize_item(item) for item in items]


def _get_or_404(db: Session, model, obj_id: int):
    obj = db.query(model).filter(model.id == obj_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return obj


@router.get("/categories")
def list_categories(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(Category).order_by(Category.sort_order), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/categories")
def create_category(payload: CategoryCreate, db: Session = Depends(get_db)):
    obj = Category(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/categories/{category_id}")
def update_category(category_id: int, payload: CategoryUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Category, category_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(_serialize_item(obj))


@router.delete("/categories/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Category, category_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/subcategories")
def list_subcategories(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(Subcategory).order_by(Subcategory.sort_order), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/subcategories")
def create_subcategory(payload: SubcategoryCreate, db: Session = Depends(get_db)):
    obj = Subcategory(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/subcategories/{subcategory_id}")
def update_subcategory(subcategory_id: int, payload: SubcategoryUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Subcategory, subcategory_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(_serialize_item(obj))


@router.delete("/subcategories/{subcategory_id}")
def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Subcategory, subcategory_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/products")
def list_products(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(Product).order_by(Product.created_at.desc()), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/products")
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    obj = Product(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/products/{product_id}")
def update_product(product_id: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Product, product_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(_serialize_item(obj))


@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Product, product_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/product-images")
def list_product_images(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(ProductImage), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/product-images")
def create_product_image(payload: ProductImageCreate, db: Session = Depends(get_db)):
    obj = ProductImage(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/product-images/{image_id}")
def update_product_image(image_id: int, payload: ProductImageUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, ProductImage, image_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(_serialize_item(obj))


@router.delete("/product-images/{image_id}")
def delete_product_image(image_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, ProductImage, image_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/category-images")
def list_category_images(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(CategoryImage), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/category-images")
def create_category_image(payload: CategoryImageCreate, db: Session = Depends(get_db)):
    obj = CategoryImage(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/category-images/{image_id}")
def update_category_image(image_id: int, payload: CategoryImageUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, CategoryImage, image_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(_serialize_item(obj))


@router.delete("/category-images/{image_id}")
def delete_category_image(image_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, CategoryImage, image_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/testimonials")
def list_testimonials(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(Testimonial), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/testimonials")
def create_testimonial(payload: TestimonialCreate, db: Session = Depends(get_db)):
    obj = Testimonial(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/testimonials/{testimonial_id}")
def update_testimonial(testimonial_id: int, payload: TestimonialUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Testimonial, testimonial_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(_serialize_item(obj))


@router.delete("/testimonials/{testimonial_id}")
def delete_testimonial(testimonial_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Testimonial, testimonial_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/gallery-images")
def list_gallery_images(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(GalleryImage), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/gallery-images")
def create_gallery_image(payload: GalleryImageCreate, db: Session = Depends(get_db)):
    obj = GalleryImage(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/gallery-images/{image_id}")
def update_gallery_image(image_id: int, payload: GalleryImageUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, GalleryImage, image_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(_serialize_item(obj))


@router.delete("/gallery-images/{image_id}")
def delete_gallery_image(image_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, GalleryImage, image_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/content-blocks")
def list_content_blocks(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(ContentBlock), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.post("/content-blocks")
def create_content_block(payload: ContentBlockCreate, db: Session = Depends(get_db)):
    obj = ContentBlock(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(_serialize_item(obj))


@router.put("/content-blocks/{block_id}")
def update_content_block(block_id: int, payload: ContentBlockUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, ContentBlock, block_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(obj.__dict__)


@router.delete("/content-blocks/{block_id}")
def delete_content_block(block_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, ContentBlock, block_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/inquiries")
def list_inquiries(page: int = 1, page_size: int = Query(20, le=100), db: Session = Depends(get_db)):
    items, total = paginate(db.query(Inquiry).order_by(Inquiry.created_at.desc()), page, page_size)
    return api_response({"items": _serialize(items), "page": page, "page_size": page_size, "total": total})


@router.get("/inquiries/{inquiry_id}")
def get_inquiry(inquiry_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Inquiry, inquiry_id)
    return api_response(_serialize_item(obj))


@router.put("/inquiries/{inquiry_id}")
def update_inquiry(inquiry_id: int, payload: InquiryUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Inquiry, inquiry_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(obj.__dict__)


@router.delete("/inquiries/{inquiry_id}")
def delete_inquiry(inquiry_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Inquiry, inquiry_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.get("/settings")
def list_settings(db: Session = Depends(get_db)):
    items = db.query(Setting).all()
    return api_response({"items": _serialize(items)})


@router.post("/settings")
def create_setting(payload: SettingCreate, db: Session = Depends(get_db)):
    obj = Setting(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return api_response(obj.__dict__)


@router.put("/settings/{setting_id}")
def update_setting(setting_id: int, payload: SettingUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Setting, setting_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    return api_response(obj.__dict__)


@router.delete("/settings/{setting_id}")
def delete_setting(setting_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, Setting, setting_id)
    db.delete(obj)
    db.commit()
    return api_response({"deleted": True})


@router.post("/media/upload")
def upload_media(file: UploadFile = File(...), folder: str | None = None, db: Session = Depends(get_db)):
    uploaded = save_upload(file, folder)
    return api_response(uploaded)
