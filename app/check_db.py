from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from models import Product
from core.db import SessionLocal

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/products")
def read_products(db: Session = Depends(get_db)):
    return db.query(Product).all()
