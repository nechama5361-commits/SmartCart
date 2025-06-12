from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class ShoppingListItem(Base):
    __tablename__ = "shoppinglistitems"

    id = Column(Integer, primary_key=True, index=True)
    shopping_list_id = Column(Integer, ForeignKey("shoppinglists.id", ondelete="CASCADE"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, default=1)

    shopping_list = relationship("ShoppingList", back_populates="items")
    product = relationship("Product")
