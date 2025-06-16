# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from db_models import Product
# # from core.db import SessionLocal
# from api.check_db import SessionLocal


# router = APIRouter()

# # Dependency
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @router.get("/products")
# def read_products(db: Session = Depends(get_db)):
#     return db.query(Product).all()


# app/api/routes/check_db.py



from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db_models.product import Product
from core.db import SessionLocal 
from db_models.brand import Brand


router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/products")
def read_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

#     @router.get("/brands")
# def read_brands(db: Session = Depends(get_db)):
#     return db.query(Brand).all()

