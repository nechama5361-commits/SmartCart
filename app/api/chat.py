from fastapi import APIRouter, Header, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from app.utils.session_manager import SessionManager

router = APIRouter()
session_manager = SessionManager()

@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest, session_id: str = Header(...)):
    session = session_manager.get_session(session_id)
    step = session.get("step", 0)
    data = session.get("data", {})

    if step == 0:
        reply = "Hello! What product do you want to buy?"
        session = {"step": 1, "data": {"products": []}}
    elif step == 1:
        if request.message.lower() == "no":
            reply = f"Got it. You want to buy: {', '.join(data['products'])}. Do you have any delivery preferences?"
            session["step"] = 2
        else:
            data.setdefault("products", []).append(request.message)
            reply = "Got it. Anything else?"
    elif step == 2:
        reply = "Thanks for your delivery preference. We'll process your order soon."
        session["step"] = 3
    else:
        reply = "Thanks for your message. We'll continue later."

    session_manager.update_session(session_id, session)
    return ChatResponse(reply=reply)
