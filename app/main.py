# from fastapi import FastAPI
# from api import chat
# from api import check_db

# app = FastAPI()

# app.include_router(chat.router)
# app.include_router(check_db.router)

from fastapi import FastAPI
from api import chat, check_db
from core import db
from db_models import brand, product, purchase, purchase_product

app = FastAPI()

# יוצרת את כל הטבלאות במסד הנתונים
db.Base.metadata.create_all(bind=db.engine)

app.include_router(chat.router)
app.include_router(check_db.router)

