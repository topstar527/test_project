from sqlalchemy import (
    Column,
    Integer,
    String,
    Enum,
    DateTime,
    text,
)
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.utils.enums import CompanyTypeEnum


class Company(Base):
    __tablename__ = "companies"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    max_users = Column(Integer, nullable=False)
    company_type = Column(Enum(CompanyTypeEnum), default=CompanyTypeEnum.CUSTOMER)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    domains = relationship(
        "CompanyDomain", back_populates="company", cascade="all, delete-orphan"
    )
    users = relationship("User", back_populates="company", cascade="all, delete-orphan")
    subscriptions = relationship(
        "CompanySubscription", back_populates="company", cascade="all, delete-orphan"
    )
    usage = relationship(
        "CompanyUsage", back_populates="company", cascade="all, delete-orphan"
    )
