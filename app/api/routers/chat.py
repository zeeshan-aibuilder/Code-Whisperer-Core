from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.schemas import ChatRequest
from app.services.ai_service import ai_service
from app.db.database import get_db
from app.models import db_models
from fastapi import UploadFile, File
from app.models.schemas import VisionRequest

router = APIRouter()


# 1. 💬 Chat Endpoint (With Auto DB Save)
@router.post("/ask_code")
async def ask_whisperer(request: ChatRequest, db: Session = Depends(get_db)):
    try:
        # Step A: Check agar session already hai, nahi toh naya banao
        session = (
            db.query(db_models.ChatSession)
            .filter(db_models.ChatSession.id == request.session_id)
            .first()
        )
        if not session:
            title = request.question[:25] + "..."  # Pehle sawal se title banao
            session = db_models.ChatSession(id=request.session_id, title=title)
            db.add(session)
            db.commit()

        # Step B: User ka message DB mein save karo
        user_msg = db_models.ChatMessage(
            session_id=request.session_id, role="user", content=request.question
        )
        db.add(user_msg)
        db.commit()

        # Step C: AI Engine se jawab lo (Web Search ka parameter pass karo)
        answer = ai_service.get_answer(
            request.question, request.history, request.web_search
        )

        # Step D: AI ka jawab DB mein save karo
        ai_msg = db_models.ChatMessage(
            session_id=request.session_id, role="assistant", content=answer
        )
        db.add(ai_msg)
        db.commit()

        return {"status": "success", "question": request.question, "answer": answer}

    except Exception as e:
        return {"status": "error", "message": str(e)}


# 2. 📂 Get All Sessions (Sidebar ke liye)
@router.get("/sessions")
def get_all_sessions(db: Session = Depends(get_db)):
    # Saari chats ko latest time ke hisaab se sort kar ke nikalna
    sessions = (
        db.query(db_models.ChatSession)
        .order_by(db_models.ChatSession.created_at.desc())
        .all()
    )
    return {"status": "success", "sessions": sessions}


# 3. 📜 Get Specific Session History (Purani chat load karne ke liye)
@router.get("/sessions/{session_id}")
def get_session_history(session_id: str, db: Session = Depends(get_db)):
    messages = (
        db.query(db_models.ChatMessage)
        .filter(db_models.ChatMessage.session_id == session_id)
        .order_by(db_models.ChatMessage.id)
        .all()
    )
    if not messages:
        raise HTTPException(status_code=404, detail="Chat not found")

    # Isko format kar ke bhejte hain taake frontend easily samajh sake
    history = [{"role": msg.role, "content": msg.content} for msg in messages]
    return {"status": "success", "session_id": session_id, "history": history}


@router.post("/upload_file")
async def upload_code_file(file: UploadFile = File(...)):
    try:

        content = await file.read()

        text_content = content.decode("utf-8")

        safe_content = text_content[:15000]

        return {
            "status": "success",
            "filename": file.filename,
            "content": f"\n\n--- FILE: {file.filename} ---\n```\n{safe_content}\n```\n",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": "Only readable text/code files are allowed.",
        }


# 5. 🖼️ Vision Endpoint (Image to Code)
@router.post("/vision_code")
async def ask_vision_agent(request: VisionRequest, db: Session = Depends(get_db)):
    try:
        # Step A: Session Check
        session = (
            db.query(db_models.ChatSession)
            .filter(db_models.ChatSession.id == request.session_id)
            .first()
        )
        if not session:
            session = db_models.ChatSession(
                id=request.session_id, title="Image to Code UI..."
            )
            db.add(session)
            db.commit()

        # Step B: User ka message save karo
        user_msg = db_models.ChatMessage(
            session_id=request.session_id,
            role="user",
            content=f"[Uploaded UI Image] {request.prompt}",
        )
        db.add(user_msg)
        db.commit()

        # Step C: Vision Model se HTML/CSS likhwao
        answer = ai_service.get_vision_code(request.image_base64, request.prompt)

        # Step D: AI ka Code save karo
        ai_msg = db_models.ChatMessage(
            session_id=request.session_id, role="assistant", content=answer
        )
        db.add(ai_msg)
        db.commit()

        return {"status": "success", "answer": answer}

    except Exception as e:
        return {"status": "error", "message": str(e)}
