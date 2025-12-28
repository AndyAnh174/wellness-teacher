from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class ChatMessage(BaseModel):
    role: str # "user" or "assistant"
    content: str

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None # If None, generate new
    history: Optional[List[ChatMessage]] = [] # Optional explicit history

class Source(BaseModel):
    filename: str
    chunk_text: str
    score: float

class ChatResponse(BaseModel):
    answer: str
    sources: List[Source] = []
    conversation_id: str
