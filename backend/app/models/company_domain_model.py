from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    text,
)
from sqlalchemy.orm import relationship
from ..database.database import Base


class CompanyDomain(Base):
    __tablename__ = "company_domains"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    domain = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    company = relationship("Company", back_populates="domains")
