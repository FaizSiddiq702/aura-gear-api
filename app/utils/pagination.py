from sqlalchemy.orm import Query

from app.core.constants import LIMITS


def paginate(query: Query, page: int, page_size: int):
    page_size = min(page_size, LIMITS["max_page_size"])
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()
    return items, total
