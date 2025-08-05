from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    DateTime,
    Index,
    text,
)
from sqlalchemy.orm import relationship
from ..database.database import Base


class CompanyUsage(Base):
    __tablename__ = "company_usage"
    __table_args__ = (
        Index("idx_company_usage_company_id", "company_id"),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    used_credits = Column(Integer, default=0)
    total_credits = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    company = relationship("Company", back_populates="usage")
