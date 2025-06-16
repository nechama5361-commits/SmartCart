from sqlalchemy import Column, Integer, ForeignKey, TIMESTAMP, Enum, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base
import enum

class PurchaseStatus(enum.Enum):
    draft = "draft"
    completed = "completed"
    discarded = "discarded"

class PurchaseCandidate(Base):
    __tablename__ = "purchasecandidates"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    status = Column(Enum(PurchaseStatus), nullable=False)
    store_id = Column(Integer, ForeignKey("stores.id"))
    chosen_store_id = Column(Integer, ForeignKey("stores.id"))
    final_price = Column(Float)

    user = relationship("User", back_populates="purchase_candidates")
    store = relationship("Store", foreign_keys=[store_id])
    chosen_store = relationship("Store", foreign_keys=[chosen_store_id])
    items = relationship("PurchaseCandidateItem", back_populates="candidate", cascade="all, delete")
