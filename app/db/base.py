from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


from app.models import (
    admin_user,
    category,
    category_image,
    subcategory,
    product,
    product_image,
    testimonial,
    gallery_image,
    content_block,
    inquiry,
    setting,
)
