from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Product
from core.db import SessionLocal

router = APIRouter()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/products")
def read_products(db: Session = Depends(get_db)):
    return db.query(Product).all()
