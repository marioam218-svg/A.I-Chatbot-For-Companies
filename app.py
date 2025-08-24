from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
import openai
import os

app = FastAPI()

# Load OpenAI API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

# Serve chat page
@app.get("/", response_class=HTMLResponse)
async def serve_chat():
    with open("chat.html", "r", encoding="utf-8") as f:
        return f.read()

# Handle chatbot responses
@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message")
    business = data.get("business", "default")  # default if none provided

    # Customize system prompt per business
    business_prompts = {
        "default": "You are a friendly assistant for general inquiries.",
        "coffee_shop": "You are a helpful assistant for a coffee shop. Provide opening hours, menu info, and promotions.",
        "bookstore": "You are a friendly bookstore assistant. Give book recommendations and stock info."
    }

    system_prompt = business_prompts.get(business, business_prompts["default"])

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
    )

    reply = response["choices"][0]["message"]["content"]
    return JSONResponse({"reply": reply})
