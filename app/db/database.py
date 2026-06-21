from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Yeh database.db file mere project folder mein khud ban jayegi
SQLALCHEMY_DATABASE_URL = "sqlite:///./code_whisperer.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


# DB Dependency for FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
