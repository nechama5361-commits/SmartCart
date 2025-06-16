from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, DateTime, Boolean, Enum, ARRAY
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base
import enum
from .base import Base

class PurchaseCandidateItem(Base):
    __tablename__ = "purchasecandidateitems"

    id = Column(Integer, primary_key=True)
    candidate_id = Column(Integer, ForeignKey("purchasecandidates.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"))
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
    available = Column(Boolean, nullable=False)

    candidate = relationship("PurchaseCandidate", back_populates="items")
    product = relationship("Product", back_populates="candidate_items")