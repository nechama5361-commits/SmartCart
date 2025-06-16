from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base  # זהו Base משותף שמוגדר בקובץ אחר (נפרט למטה)

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(Text)
    brand_id = Column(Integer, ForeignKey("brands.id"))
    weight = Column(Float)
    weight_unit = Column(String(20))

    brand = relationship("Brand", back_populates="products")
    candidate_items = relationship("PurchaseCandidateItem", back_populates="product")
