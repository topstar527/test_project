from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Date,
    ForeignKey,
    Enum,
    DateTime,
    Index,
    text,
)
from sqlalchemy.orm import relationship
from .user_application_access_model import UserApplicationAccess
from app.database.database import Base
from app.utils.enums import UserTypeEnum
from .customer_assignment_model import CustomerAssignment


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        Index(
            "idx_users_expiry_date",
            "expiry_date",
            postgresql_where=text("expiry_date IS NOT NULL"),
        ),
        Index("idx_users_type", "user_type"),
        Index("idx_users_customer_ref", "customer_reference"),
        Index("idx_users_company_id", "company_id"),
        Index("idx_users_active", "is_active"),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    fname = Column(String(100))
    lname = Column(String(100))
    username = Column(String(100), unique=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    is_active = Column(Boolean, default=True)
    expiry_date = Column(Date, nullable=True)  # NULL means never expires
    user_type = Column(Enum(UserTypeEnum), default=UserTypeEnum.EMPLOYEE)
    customer_reference = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    company = relationship("Company", back_populates="users")
    roles = relationship("Role", secondary="demo.user_roles", back_populates="users")
    user_usage = relationship(
        "UserUsage", back_populates="user", cascade="all, delete-orphan"
    )
    application_access = relationship(
        "UserApplicationAccess",
        back_populates="user",
        cascade="all, delete-orphan",
        foreign_keys=[UserApplicationAccess.user_id],
    )

    broker_assignments = relationship(
        "CustomerAssignment",
        foreign_keys=[CustomerAssignment.broker_user_id],
        back_populates="broker",
    )
    customer_assignments = relationship(
        "CustomerAssignment",
        foreign_keys=[CustomerAssignment.customer_user_id],
        back_populates="customer",
    )
