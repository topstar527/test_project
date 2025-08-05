from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    DateTime,
    UniqueConstraint,
    Index,
    text,
)
from ..database.database import Base


class UserRole(Base):
    __tablename__ = "user_roles"
    __table_args__ = (
        UniqueConstraint("user_id", "role_id"),
        Index("idx_user_roles_user_id", "user_id"),
        Index("idx_user_roles_role_id", "role_id"),
        {"schema": "demo"},
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    role_id = Column(Integer, ForeignKey("demo.roles.id", ondelete="CASCADE"))
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))
