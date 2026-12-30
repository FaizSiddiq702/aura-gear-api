from typing import Any, NamedTuple

from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session


class PageParams(NamedTuple):
    page: int
    page_size: int


def paginate(db: Session, query: Select, params: PageParams) -> dict[str, Any]:
    total = db.scalar(select(func.count()).select_from(query.order_by(None).subquery()))
    items = db.scalars(query.offset((params.page - 1) * params.page_size).limit(params.page_size)).all()
    return {"items": items, "page": params.page, "page_size": params.page_size, "total": total}
