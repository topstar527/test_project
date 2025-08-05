from pydantic import BaseModel
from app.utils.enums import CompanyTypeEnum
from datetime import datetime


class CompanyBase(BaseModel):
    name: str
    max_users: int
    company_type: CompanyTypeEnum


class CompanyResponse(CompanyBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
