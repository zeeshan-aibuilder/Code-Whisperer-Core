from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routers.chat import router as chat_router
from app.db.database import engine, Base
from app.models import db_models

db_models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Code Whisperer API", description="My Private AI Coding Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Code Whisperer API is running"}
