from pydantic import BaseModel, Field

from app.schemas.shared import RecordOut


class SettingCreate(BaseModel):
    key: str = Field(min_length=1, max_length=120)
    value: dict


class SettingUpdate(BaseModel):
    value: dict | None = None


class SettingOut(RecordOut):
    key: str
    value: dict
