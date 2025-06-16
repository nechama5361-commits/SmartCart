from sqlalchemy.orm import Session
from db_models import Product, Brand

# def creat_product(
#     db: Session,
#     product_list:dict
# ) -> Product:
#     # חיפוש החברה לפי שם
#     brand = db.query(Brand).filter_by(name=product_list["brand"]).first()

#     if not brand:
#         brand = Brand(name=product_list["brand"])
#         db.add(brand)
#         db.commit()
#         db.refresh(brand)

#     # חיפוש המוצר לפי שם + חברה + משקל
#     product = db.query(Product).filter_by(
#         name=product_list["current_product"],
#         brand_id=brand.id,
#         weight=product_list["weight"],
#     ).first()

#     if product:
#         return product

#     # אם לא קיים – יוצרים מוצר חדש
#     product = Product(
#         name=product_list["current_product"],
#         description="description",
#         brand_id=brand.id,
#         weight=product_list["weight"],
#         weight_unit = "גרם"

#     )
#     db.add(product)
#     db.commit()
#     db.refresh(product)
#     return product



def creat_product(
    db: Session,
    product_list: dict
) -> Product:
    # חיפוש החברה לפי שם
    brand = db.query(Brand).filter_by(name=product_list["brand"]).first()

    if not brand:
        brand = Brand(name=product_list["brand"])
        db.add(brand)
        db.commit()
        db.refresh(brand)

    # חיפוש המוצר לפי שם + חברה + משקל
    product = db.query(Product).filter_by(
        name=product_list["name"],
        brand_id=brand.id,
        weight=product_list["weight"],
    ).first()

    if product:
        return product

    # אם לא קיים – יוצרים מוצר חדש
    product = Product(
        name=product_list["name"],
        description="description",
        brand_id=brand.id,
        weight=product_list["weight"],
        weight_unit="גרם"
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

