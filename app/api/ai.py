from fastapi import APIRouter, Query
from services.ai.factory import get_ai_provider
import json

router = APIRouter()

@router.get("/parse_items")
async def parse_items(sentence: str = Query(...)):
    provider = get_ai_provider("openai")
    raw = await provider.generate_text(sentence)

    try:
        parsed = json.loads(raw)
        return parsed
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw_response": raw}
