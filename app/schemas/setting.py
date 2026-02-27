from pydantic import BaseModel, ConfigDict


class SettingBase(BaseModel):
    key: str
    value: dict


class SettingCreate(SettingBase):
    pass


class SettingUpdate(BaseModel):
    value: dict | None = None


class SettingOut(SettingBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
