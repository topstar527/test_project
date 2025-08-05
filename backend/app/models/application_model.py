from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Index,
    text,
)
from sqlalchemy.orm import relationship
from ..database.database import Base


class Application(Base):
    __tablename__ = "applications"
    __table_args__ = (
        Index("idx_applications_code", "code"),
        Index("idx_applications_active", "is_active"),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    code = Column(String(50), unique=True, nullable=False)
    description = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    subscriptions = relationship(
        "CompanySubscription",
        back_populates="application",
        cascade="all, delete-orphan",
    )
    user_access = relationship(
        "UserApplicationAccess",
        back_populates="application",
        cascade="all, delete-orphan",
    )
