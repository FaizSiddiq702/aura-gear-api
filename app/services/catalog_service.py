"""Public catalogue reads. Hidden categories and unpublished products never leave this module."""

from sqlalchemy import Select, select
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.product import Product
from app.models.subcategory import Subcategory


def categories_query() -> Select[tuple[Category]]:
    return select(Category).where(Category.is_active).order_by(Category.sort_order, Category.id)


def list_subcategories(db: Session, category_slug: str) -> list[Subcategory]:
    query = (
        select(Subcategory)
        .join(Category)
        .where(Category.slug == category_slug, Category.is_active, Subcategory.is_active)
        .order_by(Subcategory.sort_order, Subcategory.id)
    )
    return list(db.scalars(query))


def products_query(
    category: str | None = None, subcategory: str | None = None, q: str | None = None
) -> Select[tuple[Product]]:
    query = (
        select(Product)
        .join(Subcategory)
        .join(Category)
        .where(Product.status == "active", Subcategory.is_active, Category.is_active)
        .order_by(Product.created_at.desc(), Product.id.desc())
    )
    if category:
        query = query.where(Category.slug == category)
    if subcategory:
        query = query.where(Subcategory.slug == subcategory)
    if q:
        query = query.where(Product.name.icontains(q, autoescape=True))
    return query


def get_product(db: Session, slug: str) -> Product | None:
    return db.scalar(products_query().where(Product.slug == slug))
