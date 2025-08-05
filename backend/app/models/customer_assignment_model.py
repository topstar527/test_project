from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey,
    DateTime,
    UniqueConstraint,
    Index,
    text,
)
from sqlalchemy.orm import relationship
from ..database.database import Base


class CustomerAssignment(Base):
    __tablename__ = "customer_assignments"
    __table_args__ = (
        UniqueConstraint("customer_user_id", "broker_user_id", "assignment_type"),
        Index("idx_customer_assignments_customer", "customer_user_id"),
        Index("idx_customer_assignments_broker", "broker_user_id"),
        Index("idx_customer_assignments_active", "is_active"),
        Index("idx_customer_assignments_type", "assignment_type"),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    customer_user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    broker_user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    assignment_type = Column(String(50), default="PRIMARY")
    assigned_date = Column(DateTime(timezone=True), server_default=text("now()"))
    assigned_by = Column(Integer, ForeignKey("demo.users.id", ondelete="SET NULL"))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    customer = relationship(
        "User", foreign_keys=[customer_user_id], back_populates="customer_assignments"
    )
    broker = relationship(
        "User", foreign_keys=[broker_user_id], back_populates="broker_assignments"
    )
    assigned_by_user = relationship("User", foreign_keys=[assigned_by])
