

from sqlalchemy.orm import Session
from db_models.purchase import Purchase
from db_models.purchase_product import PurchaseProduct

def create_purchase(db: Session, user_id: int, store_id: int, total_price: float, products: list[dict]):
    purchase = Purchase(
        user_id=user_id,
        store_id=store_id,
        total_price=total_price
    )
    db.add(purchase)
    db.flush()  # נדרש כדי לקבל את ה-ID של הרכישה לפני הוספת המוצרים

    for p in products:
        purchase_product = PurchaseProduct(
            purchase_id=purchase.id,
            product_id=p["product_id"],
            unit_price=p["unit_price"],
            quantity=p["quantity"],
            total_price=p["unit_price"] * p["quantity"]
        )
        db.add(purchase_product)

    db.commit()
    db.refresh(purchase)
    return purchase

