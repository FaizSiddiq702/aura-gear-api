from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.product import Product
from app.models.subcategory import Subcategory
from app.utils.pagination import paginate


def list_categories(db: Session, page: int, page_size: int):
    query = db.query(Category).order_by(Category.sort_order)
    return paginate(query, page, page_size)


def list_subcategories(db: Session, category_slug: str):
    return (
        db.query(Subcategory)
        .join(Category)
        .filter(Category.slug == category_slug)
        .order_by(Subcategory.sort_order)
        .all()
    )


def list_products(db: Session, page: int, page_size: int, category: str | None, subcategory: str | None):
    query = db.query(Product)
    if subcategory:
        query = query.join(Subcategory).filter(Subcategory.slug == subcategory)
    elif category:
        query = query.join(Subcategory).join(Category).filter(Category.slug == category)
    return paginate(query, page, page_size)


def get_product(db: Session, slug: str):
    return db.query(Product).filter(Product.slug == slug).first()
