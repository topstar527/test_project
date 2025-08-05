from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    text,
)
from sqlalchemy.orm import relationship
from ..database.database import Base


class Role(Base):
    __tablename__ = "roles"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String(100), unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    users = relationship("User", secondary="demo.user_roles", back_populates="roles")
