from datetime import datetime

from pydantic import BaseModel


class UserBase(BaseModel):
    username: str
    real_name: str | None = None
    phone: str | None = None
    email: str | None = None
    role: str = "employee"


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    real_name: str | None = None
    phone: str | None = None
    email: str | None = None
    role: str | None = None
    is_active: bool | None = None


class UserResponse(UserBase):
    id: int
    avatar: str | None = None
    employee_id: int | None = None
    is_active: bool = True
    created_at: datetime | None = None

    model_config = {"from_attributes": True}


class UserInfo(BaseModel):
    id: int
    username: str
    real_name: str | None = None
    avatar: str | None = None
    role: str
    employee_id: int | None = None

    model_config = {"from_attributes": True}
