from sqlalchemy import Column, Integer, String, Float, Text
from .base import Base

class Store(Base):
    __tablename__ = "stores"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    store_url = Column(Text)
    delivery_fee = Column(Float, default=0)
    min_order_price = Column(Float, default=0)
