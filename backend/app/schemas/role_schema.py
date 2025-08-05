from pydantic import BaseModel
from datetime import datetime


class Role(BaseModel):
    role_name: str


class RoleResponse(Role):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
