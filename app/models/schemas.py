from pydantic import BaseModel
from typing import List, Optional


# Frontend se aane wale purane messages
class Message(BaseModel):
    role: str  # 'user' ya 'assistant'
    content: str


# API ko hit karne wala main packet
class ChatRequest(BaseModel):
    question: str
    session_id: str
    history: List[Message] = []  # Memory list
