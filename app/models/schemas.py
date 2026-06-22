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
    history: List[Message] = []
    web_search: bool = False

# Yeh request frontend se Base64 image pakregi
class VisionRequest(BaseModel):
    session_id: str
    image_base64: str
    prompt: str = "Create a pixel-perfect HTML/CSS code for this UI design."
