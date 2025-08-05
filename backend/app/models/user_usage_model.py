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


class UserUsage(Base):
    __tablename__ = "user_usage"
    __table_args__ = (Index("idx_user_usage_user_id", "user_id"), {"schema": "demo"})

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    used_credits = Column(Integer, default=0)
    total_credits = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    user = relationship("User", back_populates="user_usage")
    details = relationship(
        "UserUsageDetail", back_populates="user_usage", cascade="all, delete-orphan"
    )
