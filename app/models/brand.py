from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .base import Base

class Brand(Base):
    __tablename__ = "brands"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    products = relationship("Product", back_populates="brand")
