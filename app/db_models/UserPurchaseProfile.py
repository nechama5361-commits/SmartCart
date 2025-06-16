from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, DateTime, Boolean, Enum, ARRAY
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base
import enum
from .base import Base


class UserPurchaseProfile(Base):
    __tablename__ = "userpurchaseprofile"

    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    preferred_brands_id = Column(ARRAY(Text))
    frequent_products = Column(ARRAY(Text))
    excluded_products = Column(ARRAY(Text))
    avg_spending_per_week = Column(Float)
    last_purchase_date = Column(DateTime)
    recommendation_opt_in = Column(Boolean, default=True)
    dietary_tags = Column(ARRAY(Text))
    usual_store_ids = Column(ARRAY(Text))
    custom_notes = Column(Text)

    user = relationship("User", back_populates="user_purchase_profile")
