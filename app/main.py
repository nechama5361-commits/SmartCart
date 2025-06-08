from fastapi import FastAPI
from api import chat
from api import check_db

app = FastAPI()

app.include_router(chat.router)
app.include_router(check_db.router)
