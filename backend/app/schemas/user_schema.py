from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import date
from app.utils.enums import UserTypeEnum
from .company_schema import CompanyResponse
from .role_schema import RoleResponse


class UserBase(BaseModel):
    email: EmailStr
    fname: str
    lname: str
    username: str
    company_id: int
    is_active: bool
    expiry_date: Optional[date]
    user_type: UserTypeEnum


class UserCreate(UserBase):
    role_ids: List[int]


class UserUpdate(UserBase):
    role_ids: List[int]


class UserResponse(UserBase):
    id: int
    customer_reference: Optional[str]
    company: CompanyResponse
    roles: List[RoleResponse]

    class Config:
        from_attributes = True
