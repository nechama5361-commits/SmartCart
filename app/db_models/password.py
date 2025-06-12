from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from .base import Base

class Password(Base):
    __tablename__ = "passwords"

    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    hash_password = Column(Text, nullable=False)

    user = relationship("User", back_populates="password")
