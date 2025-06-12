
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from core.config import DATABASE_URL  # ייבוא משתנה הסביבה בצורה בטוחה


# DATABASE_URL = "postgresql://postgres:tm4954@localhost:5432/smart_cart"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()




