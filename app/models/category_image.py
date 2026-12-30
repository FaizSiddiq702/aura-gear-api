from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin


class CategoryImage(Base, TimestampMixin):
    __tablename__ = "category_images"

    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    url: Mapped[str] = mapped_column(String(500))
    variant: Mapped[str] = mapped_column(String(50), default="primary")
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    category = relationship("Category", back_populates="images")
