"""Create, read, update and delete shared by the admin routes."""

from fastapi import HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.base import Base


def get_or_404[ModelT: Base](db: Session, model: type[ModelT], obj_id: int) -> ModelT:
    obj = db.get(model, obj_id)
    if obj is None:
        raise HTTPException(status_code=404, detail="Not found")
    return obj


def create[ModelT: Base](db: Session, model: type[ModelT], payload: BaseModel) -> ModelT:
    obj = model(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update[ModelT: Base](db: Session, model: type[ModelT], obj_id: int, payload: BaseModel) -> ModelT:
    """Change only the fields the client sent."""
    obj = get_or_404(db, model, obj_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        if value is None and not model.__table__.columns[key].nullable:
            raise HTTPException(status_code=422, detail=f"{key} cannot be null")
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete[ModelT: Base](db: Session, model: type[ModelT], obj_id: int) -> dict[str, bool]:
    db.delete(get_or_404(db, model, obj_id))
    db.commit()
    return {"deleted": True}
