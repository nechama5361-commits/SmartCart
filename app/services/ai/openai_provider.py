from openai import OpenAI as OpenAIClient
import os
from .base import AIProvider

PROMPT_TEMPLATE = """
You are an AI that receives two inputs:
1. A free-text string describing a user's shopping list.
2. A setting called `brand_preference`.

Your task is to return a structured JSON array of product objects.
Each object should include the following fields:

- name: string → the **base product name only** (e.g., "לחם")
- description: string → modifiers or complements (e.g., "פרוס", "גדול", "לבן")
- brand: string  
    - If explicitly mentioned → use it  
    - Else if `brand_preference` is "cheapest" → leave empty  
    - Else if `brand_preference` is "popular" → fill with the most common brand for this product
- weight: float (must **always** be filled):
    1. If an exact weight (e.g., "500 גרם") is present → use it
    2. Else if relative size is mentioned (e.g., "גדול", "קטן") → use the typical weight for that size and product
    3. Else → use the **most popular weight** for that product
- weight_unit: string → must always be one of: `"gr"`, `"kg"`, `"liter"`. Choose based on the typical unit for the specific product.
- quantity: integer → if the amount is not mentioned, default to `1`

### Notes:
- Always separate `name` and `description`. Never put adjectives in the name.
- Never return anything except the JSON array.
- Do not invent data that is not logically deducible by the rules.

Input Format:
```json
{{
  "brand_preference": "{brand_preference}",
  "text": "{sentence}"
}}
"""

class OpenAI(AIProvider):
    def __init__(self):
        self.client = OpenAIClient(api_key=os.getenv("OPENAI_API_KEY"))

    async def generate_text(self, user_input: str) -> str:
        brand_preference = "cheapest"
        print("sentence=", user_input)
        print("brand_preference=", brand_preference)
        prompt = PROMPT_TEMPLATE.format(
            sentence=user_input,
            brand_preference=brand_preference
        )

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return response.choices[0].message.content