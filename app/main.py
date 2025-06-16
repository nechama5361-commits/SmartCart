import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from api import chat, check_db,ai
from core import db
from db_models import brand, product, purchase, purchase_product

load_dotenv()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL")],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


db.Base.metadata.create_all(bind=db.engine)

app.include_router(chat.router)
app.include_router(check_db.router)
app.include_router(ai.router)

