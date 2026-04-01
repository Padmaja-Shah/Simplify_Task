import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re
import json
from google import genai
from google.genai import types

# Initialize Gemini Client
GEMINI_KEY = "AIzaSyADwXvx1LHZl1Ma7uCSpFIB9qbhoVem_AM"
client = genai.Client(api_key=GEMINI_KEY)

import database

app = FastAPI(title="Kuber AI Gold Investment API (Python)")

# CORS to avoid issues if doing local dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database.init_db()

class ChatRequest(BaseModel):
    message: str

class PurchaseRequest(BaseModel):
    amountINR: float

@app.get("/")
def serve_index():
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/api/chat")
def api_chat(req: ChatRequest):
    lower_query = req.message.lower()
    
    # 2-step affirmative mock check
    if re.search(r'^(yes|yeah|sure|ok|yep|do it|okay)(\s|$|\.)', lower_query):
        return {
            "success": True,
            "data": {
                "response": "Great! Let's get you started. Click below to invest in digital gold securely.",
                "actionPrompt": True
            }
        }
        
    # Attempt real LLM call for dynamic responses
    try:
        sys_instruct = (
            "You are Kuber, an AI assistant for the Simplify Money app. "
            "Determine if the user's query is related to investing in gold or buying gold. "
            "If it is, provide a brief, supportive fact about gold investment, "
            "and end your response EXACTLY with the question: 'Would you like to start your investment journey with just ₹10?'. "
            "If it is NOT about gold, answer the question helpfully but DO NOT ask about the ₹10 investment journey. "
            "Format your response as a JSON dictionary with 'response' (your text) and 'actionPrompt' (boolean, always false)."
        )
        llm_response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=req.message,
            config=types.GenerateContentConfig(
                system_instruction=sys_instruct,
                response_mime_type="application/json",
            )
        )
        data = json.loads(llm_response.text)
        return {
            "success": True,
            "data": {
                "response": data.get("response", "Could not generate a response."),
                "actionPrompt": False
            }
        }
    except Exception as e:
        print(f"GenAI error: {e}")
        # Fallback
        return {
            "success": True,
            "data": {
                "response": "Oops! The Gemini AI is currently experiencing high demand or reached its free tier quota limits. Please wait a few seconds and try again.",
                "actionPrompt": False
            }
        }

@app.post("/api/purchase-gold")
def api_purchase_gold(req: PurchaseRequest):
    if req.amountINR <= 0:
        return {"success": False, "error": "Amount must be positive."}

    gold_price_per_gram = 7500.0
    gold_quantity = req.amountINR / gold_price_per_gram
    
    try:
        # Mock user ID since we don't have auth
        test_user_id = "user_123"
        transaction_id = database.insert_purchase(test_user_id, req.amountINR, gold_quantity)
    except Exception as e:
        return {"success": False, "error": str(e)}

    return {
        "success": True,
        "message": "Digital Gold purchased successfully",
        "receipt": {
            "transactionId": f"TXN-{str(transaction_id).zfill(6)}",
            "investedINR": req.amountINR,
            "creditedGoldGrams": round(gold_quantity, 6)
        }
    }
