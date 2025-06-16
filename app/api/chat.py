from fastapi import APIRouter, Header, HTTPException
from schemas.chat import ChatRequest, ChatResponse
from utils.session_manager import SessionManager
from fastapi import Depends
from sqlalchemy.orm import Session
from api.check_db import get_db
from db.products_db import creat_product





router = APIRouter()
session_manager = SessionManager()



@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(
    request: ChatRequest,
    session_id: str = Header(...),
    db: Session = Depends(get_db)  # 👈 נדרש אם נשתמש ב-DB
):
    session = session_manager.get_session(session_id)
    step = session.get("step", 0)
    data = session.get("data", {"products": []})

    message = request.message.strip()


    if step == 0:
        reply = "שלום! איזה מוצר תרצה לקנות?"
        session = {"step": 1, "data": {"products": []}}

    elif step == 1:
        data["current_product"] = message
        reply = f"כמה יחידות של {message} אתה צריך?"
        session["step"] = 2

    elif step == 2:
        data["quantity"] = message
        reply = f"איזו חברה של {data['current_product']} אתה מעדיף?"
        session["step"] = 3

    elif step == 3:
        data["brand"] = message
        reply = f"מה המשקל של {data['current_product']} שאתה מחפש? (למשל 500 גרם / 1 ק\"ג)"
        session["step"] = 4

    elif step == 4:
        data["weight"] = message

        # הכנה של המוצר הסופי
        product_entry = {
            "name": data["current_product"],
            "quantity": data["quantity"],
            "brand": data["brand"],
            "weight": data["weight"]
        }

        if "products" not in data:
            data["products"] = []
        data["products"].append(product_entry)

        # 🕸️ כאן קוראים לפונקציה של Web Scraping
        product = creat_product(db, product_entry)

        # scrape_product(product_entry)  # פונקציה שאת יכולה להגדיר בקובץ אחר

        # ניקוי זמני
        del data["current_product"]
        del data["quantity"]
        del data["brand"]
        del data["weight"]

        reply = "רשום. תרצה להוסיף עוד מוצר?"
        session["step"] = 5

    elif step == 5:
        if message.lower() in ["לא", "לא תודה"]:
            reply = "איך נשלח את זה אליך? (שליח / איסוף עצמי)"
            session["step"] = 6
        else:
            data["current_product"] = message
            reply = f"כמה יחידות של {message} אתה צריך?"
            session["step"] = 2  # חוזרים לאיסוף פרטי מוצר חדש

    elif step == 6:
        data["delivery_method"] = message
        reply = "האם יש לך העדפה לזמן המשלוח?"
        session["step"] = 7

    elif step == 7:
        data["delivery_time"] = message

        # שמירת ההזמנה אם רוצים
        # crud.create_order(db, data)

        summary_lines = [
            "סיכום ההזמנה:",
            *[f"- {p['quantity']} של {p['name']} ({p['brand']}, {p['weight']})" for p in data["products"]],
            f"משלוח: {data['delivery_method']}",
            f"העדפת זמן: {data['delivery_time']}"
        ]
        reply = "\n".join(summary_lines) + "\n\nתודה! נתחיל להכין את ההזמנה שלך."
        session["step"] = 8

    else:
        reply = "ההזמנה הסתיימה. תודה שקנית אצלנו!"

# עדכון הסשן
    session["data"] = data
    session_manager.update_session(session_id, session)
    return ChatResponse(reply=reply)











    # if step == 0:
    #     reply = "שלום! איזה מוצר תרצה לקנות?"
    #     session = {"step": 1, "data": {"products": []}}

    # elif step == 1:
    #     data["current_product"] = message
    #     # product = creat_product(db, message)
    #     reply = f"כמה יחידות של {message} אתה צריך?"
    #     session["step"] = 2



    # elif step == 2:
    #     data["quantity"] = message
    #     product_entry = {
    #         "name": data["current_product"],
    #         "quantity": data["quantity"]
    #     }
    #     if "products" not in data:
    #         data["products"] = []
    #     data["products"].append(product_entry)
    #     del data["current_product"]
    #     del data["quantity"]
    #     reply = "רשום. תרצה להוסיף עוד מוצר?"
    #     session["step"] = 3

    # elif step == 3:
    #     if message.lower() in ["לא", "לא תודה"]:
    #         reply = "איך נשלח את זה אליך? (שליח / איסוף עצמי)"
    #         session["step"] = 4
    #     else:
    #         data["current_product"] = message
    #         product = creat_product(db, message)
    #         reply = f"כמה יחידות של {message} אתה צריך?"
    #         session["step"] = 2

    # elif step == 4:
    #     data["delivery_method"] = message
    #     reply = "האם יש לך העדפה למשלוח?"
    #     session["step"] = 5

    # elif step == 5:
    #     data["delivery_time"] = message

    #     # 👇 כאן תוכלי להשתמש ב־db כדי לשמור את ההזמנה במסד
    #     # למשל: crud.create_order(db, data)

    #     summary_lines = [
    #         "סיכום ההזמנה:",
    #         *[f"- {p['quantity']} של {p['name']}" for p in data["products"]],
    #         f"משלוח: {data['delivery_method']}",
    #         f"העדפת זמן: {data['delivery_time']}"
    #     ]
    #     reply = "\n".join(summary_lines) + "\n\nתודה! נתחיל להכין את ההזמנה שלך."
    #     session["step"] = 6

    # else:
    #     reply = "ההזמנה הסתיימה. תודה שקנית אצלנו!"

    # session["data"] = data
    # session_manager.update_session(session_id, session)
    # return ChatResponse(reply=reply)
