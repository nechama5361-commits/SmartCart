from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db  

router = APIRouter()

@router.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    try:
        db.execute("SELECT 1")
        return {"status": "success", "message": "Database connection is working!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
