from sqlalchemy import (
    Column,
    Integer,
    Boolean,
    ForeignKey,
    DateTime,
    UniqueConstraint,
    Index,
    text,
)
from sqlalchemy.orm import relationship
from ..database.database import Base


class CompanySubscription(Base):
    __tablename__ = "company_subscriptions"
    __table_args__ = (
        UniqueConstraint("company_id", "application_id"),
        Index("idx_company_subscriptions_company", "company_id"),
        Index("idx_company_subscriptions_app", "application_id"),
        Index("idx_company_subscriptions_active", "is_active"),
        Index(
            "idx_company_subscriptions_dates",
            "subscription_start_date",
            "subscription_end_date",
        ),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    application_id = Column(
        Integer, ForeignKey("demo.applications.id", ondelete="CASCADE")
    )
    subscription_start_date = Column(DateTime(timezone=True), nullable=False)
    subscription_end_date = Column(DateTime(timezone=True))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    company = relationship("Company", back_populates="subscriptions")
    application = relationship("Application", back_populates="subscriptions")
    user_accesses = relationship(
        "UserApplicationAccess",
        back_populates="company_subscription",
        cascade="all, delete-orphan",
    )
