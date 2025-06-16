from sqlalchemy import Column, Integer, String, TIMESTAMP
from sqlalchemy.orm import relationship
from .base import Base
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone_number = Column(String(20))
    created_at = Column(TIMESTAMP, server_default=func.now())

    addresses = relationship("Address", back_populates="user", cascade="all, delete-orphan")
    password = relationship("Password", back_populates="user", uselist=False, cascade="all, delete-orphan")
    purchases = relationship("Purchase", back_populates="user")
    shopping_lists = relationship("ShoppingList", back_populates="user")
    purchase_candidates = relationship("PurchaseCandidate", back_populates="user")
    user_purchase_profile = relationship("UserPurchaseProfile", back_populates="user", uselist=False)
