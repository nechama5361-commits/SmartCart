# from fastapi import APIRouter, Header, HTTPException
# from schemas.chat import ChatRequest, ChatResponse
# from utils.session_manager import SessionManager

# router = APIRouter()
# session_manager = SessionManager()

# @router.post("/chat", response_model=ChatResponse)
# def chat_endpoint(request: ChatRequest, session_id: str = Header(...)):
#     session = session_manager.get_session(session_id)
#     step = session.get("step", 0)
#     data = session.get("data", {})

#     if step == 0:
#         reply = "Hello! What product do you want to buy?"
#         session = {"step": 1, "data": {"products": []}}
#     elif step == 1:
#         if request.message.lower() == "no":
#             reply = f"Got it. You want to buy: {', '.join(data['products'])}. Do you have any delivery preferences?"
#             session["step"] = 2
#         else:
#             data.setdefault("products", []).append(request.message)
#             reply = "Got it. Anything else?"
#     elif step == 2:
#         reply = "Thanks for your delivery preference. We'll process your order soon."
#         session["step"] = 3
#     else:
#         reply = "Thanks for your message. We'll continue later."

#     session_manager.update_session(session_id, session)
#     return ChatResponse(reply=reply)
from fastapi import APIRouter, Header, HTTPException
from schemas.chat import ChatRequest, ChatResponse
from utils.session_manager import SessionManager

router = APIRouter()
session_manager = SessionManager()

@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest, session_id: str = Header(...)):
    session = session_manager.get_session(session_id)
    step = session.get("step", 0)
    data = session.get("data", {"products": []})

    message = request.message.strip()

    if step == 0:
        reply = "שלום! איזה מוצר תרצה לקנות?"
        session = {"step": 1, "data": {"products": []}}

    elif step == 1:
        data["current_product"] = message
        reply = f"כמה יחידות של {message} אתה צריך? (לדוגמה: 2 חבילות או 1 ליטר)"
        session["step"] = 2

    elif step == 2:
        data["quantity"] = message
        product_entry = {
            "name": data["current_product"],
            "quantity": data["quantity"]
        }
        data.setdefault("products", []).append(product_entry)

        data["products"].append(product_entry)
        del data["current_product"]
        del data["quantity"]
        reply = "תרצה להוסיף עוד מוצר? (כתוב 'לא' כדי להמשיך)"
        session["step"] = 3

    elif step == 3:
        if message.lower() in ["לא", "לא תודה"]:
            reply = "איך נשלח את זה אליך? (שליח / איסוף עצמי)"
            session["step"] = 4
        else:
            data["current_product"] = message
            reply = f"כמה יחידות של {message} אתה צריך?"
            session["step"] = 2

    elif step == 4:
        data["delivery_method"] = message
        reply = "האם יש לך העדפה למשלוח? (כמו 'בהקדם האפשרי', 'בין 10 ל-12', וכו')"
        session["step"] = 5

    elif step == 5:
        data["delivery_time"] = message
        summary_lines = [
            "סיכום ההזמנה:",
            *[f"- {p['quantity']} של {p['name']}" for p in data["products"]],
            f"משלוח: {data['delivery_method']}",
            f"העדפת זמן: {data['delivery_time']}"
        ]
        reply = "\n".join(summary_lines) + "\n\nתודה! נתחיל להכין את ההזמנה שלך."
        session["step"] = 6

        # TODO: Save `data` to your database here

    else:
        reply = "ההזמנה הסתיימה. תודה שקנית אצלנו!"

    session["data"] = data
    session_manager.update_session(session_id, session)
    return ChatResponse(reply=reply)

# from fastapi import APIRouter, Header, HTTPException
# from schemas.chat import ChatRequest, ChatResponse
# from utils.session_manager import SessionManager

# router = APIRouter()
# session_manager = SessionManager()

# @router.post("/chat", response_model=ChatResponse)
# def chat_endpoint(request: ChatRequest, session_id: str = Header(...)):
#     session = session_manager.get_session(session_id)
#     step = session.get("step", 0)
#     data = session.get("data", {})
#     current_product = data.get("current_product", None)

#     if step == 0:
#         reply = "שלום! איזה מוצר תרצה לרכוש?"
#         session = {"step": 1, "data": {"products": []}}

#     elif step == 1:
#         if request.message.lower() == "לא":
#             if not data["products"]:
#                 reply = "לא הוזנו מוצרים להזמנה."
#                 session["step"] = 4  # סיום
#             else:
#                 reply = "האם יש לך העדפות למשלוח?"
#                 session["step"] = 3
#         else:
#             # קיבל מוצר → לשמור את שם המוצר ולשאול על המותג
#             data["current_product"] = request.message
#             reply = f"איזה מותג של {request.message} תרצה?"
#             session["step"] = 2

#     elif step == 2:
#         # קיבל מותג → מוסיף את המוצר לרשימה
#         product_name = data.get("current_product", "מוצר לא ידוע")
#         brand_name = request.message

#         data.setdefault("products", []).append({
#             "product": product_name,
#             "brand": brand_name
#         })

#         # מנקה current_product
#         data["current_product"] = None

#         reply = "האם יש מוצר נוסף שתרצה לרכוש? אם לא, כתוב 'לא'."
#         session["step"] = 1

#     elif step == 3:
#         # קיבל העדפת משלוח
#         data["delivery_preference"] = request.message
#         reply = "תודה! ההזמנה שלך הועברה לבדיקה."
#         session["step"] = 4  # סיום

#     else:
#         reply = "תודה! נמשיך את השיחה מאוחר יותר."

#     session_manager.update_session(session_id, session)
#     return ChatResponse(reply=reply)
