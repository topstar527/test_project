from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    Index,
    text,
)
from sqlalchemy.orm import relationship
from ..database.database import Base


class UserUsageDetail(Base):
    __tablename__ = "user_usage_details"
    __table_args__ = (
        Index("idx_user_usage_details_usage_id", "user_usage_id"),
        Index("idx_user_usage_details_session", "session_id"),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    user_usage_id = Column(
        Integer, ForeignKey("demo.user_usage.id", ondelete="CASCADE")
    )
    session_id = Column(String, nullable=False)
    message_id = Column(String, nullable=False)
    used_credits = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    user_usage = relationship("UserUsage", back_populates="details")
