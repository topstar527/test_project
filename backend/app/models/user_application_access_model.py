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


class UserApplicationAccess(Base):
    __tablename__ = "user_application_access"
    __table_args__ = (
        UniqueConstraint("user_id", "application_id"),
        Index("idx_user_app_access_user_id", "user_id"),
        Index("idx_user_app_access_app_id", "application_id"),
        Index("idx_user_app_access_active", "is_active"),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    application_id = Column(
        Integer, ForeignKey("demo.applications.id", ondelete="CASCADE")
    )
    company_subscription_id = Column(
        Integer, ForeignKey("demo.company_subscriptions.id", ondelete="CASCADE")
    )
    granted_by = Column(Integer, ForeignKey("demo.users.id"))
    granted_at = Column(DateTime(timezone=True), server_default=text("now()"))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    user = relationship(
        "User", back_populates="application_access", foreign_keys=[user_id]
    )
    application = relationship("Application", back_populates="user_access")
    company_subscription = relationship(
        "CompanySubscription", back_populates="user_accesses"
    )
    granted_by_user = relationship("User", foreign_keys=[granted_by])
