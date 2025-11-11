from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreateSchema(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr
    password: str


class UserResponseSchema(BaseModel):
    first_name: str | None
    last_name: str | None
    email: EmailStr
    created_at: datetime
    updated_at: datetime
    is_superuser: bool
    is_active: bool