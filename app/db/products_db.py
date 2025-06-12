from sqlalchemy.orm import Session
from db_models import Product, Brand

def creat_product(
    db: Session,
    product_name: str,
    # brand_name: str,
    # weight: float,
) -> Product:
    # חיפוש החברה לפי שם
    # brand = db.query(Brand).filter_by(name=brand_name).first()

    # if not brand:
    #     brand = Brand(name=brand_name)
    #     db.add(brand)
    #     db.commit()
    #     db.refresh(brand)

    # חיפוש המוצר לפי שם + חברה + משקל
    product = db.query(Product).filter_by(
        name=product_name,
        # brand_id=brand.id,
        # weight=weight,
    ).first()

    if product:
        return product

    # אם לא קיים – יוצרים מוצר חדש
    product = Product(
        name=product_name,
        description="description",
        brand_id=3,
        weight=1.3,
        weight_unit = "גרם"

    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product
