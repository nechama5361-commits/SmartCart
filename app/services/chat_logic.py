def handle_message(step: int, message: str, state: dict):
    if step == 1:
        response = "שלום! איזה מוצר את מחפשת?"
        step = 2
    elif step == 2:
        state["product"] = message
        response = f"האם התכוונת ל-{message}?"
        step = 3
    elif step == 3:
        if message.lower() in ["כן", "נכון"]:
            response = "מוסיף לעגלה... ממשיך לשלב הבא."
            step = 4
        else:
            response = "אוקיי, אנא נסחי שוב את שם המוצר."
            step = 2
    else:
        response = "תודה! התהליך הסתיים."
    return step, response
