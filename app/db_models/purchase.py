from sqlalchemy import Column, Integer, Float, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class Purchase(Base):
    __tablename__ = "purchases"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    store_id = Column(Integer, ForeignKey("stores.id"))
    total_price = Column(Float, nullable=False)

    user = relationship("User", back_populates="purchases")
    store = relationship("Store")
    purchase_products = relationship("PurchaseProduct", back_populates="purchase", cascade="all, delete-orphan")
