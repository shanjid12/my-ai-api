from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import anthropic
import os

# ── Setup ──────────────────────────────────────────
app = FastAPI(title="My Personal AI API", version="1.0")

# যেকোনো website থেকে call করা যাবে
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# তোমার Anthropic API key এখানে দাও
ANTHROPIC_KEY = "sk-ant-api03-তোমার-key-এখানে"
client = anthropic.Anthropic(api_key=ANTHROPIC_KEY)

# ── Models ─────────────────────────────────────────
class ChatRequest(BaseModel):
    message: str
    system: str = "You are a helpful AI assistant. Answer in Banglish when user writes in Bangla."

class ChatResponse(BaseModel):
    reply: str
    model: str

# ── Routes ─────────────────────────────────────────

# Home - API চলছে কিনা দেখো
@app.get("/")
def home():
    return {"status": "running", "message": "আমার AI API চলছে!"}


# Chat endpoint - AI কে message পাঠাও
@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message empty!")

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",  # সবচেয়ে সস্তা model
        max_tokens=1024,
        system=req.system,
        messages=[{"role": "user", "content": req.message}]
    )

    return ChatResponse(
        reply=response.content[0].text,
        model=response.model
    )


# Biology/Pharmacy specific endpoint
@app.post("/research")
def research_chat(req: ChatRequest):
    req.system = """You are an expert Biology and Pharmacy research assistant. 
    Specialize in pharmacology, plant biology, tissue culture, antioxidants, and medicinal plants.
    Answer in Banglish when user writes in Bangla."""
    return chat(req)


# Simple GET endpoint - browser থেকে test করো
@app.get("/ask")
def ask_simple(q: str):
    req = ChatRequest(message=q)
    return chat(req)
