from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:password@localhost:13022007/ecommerce_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

documents_db = {
    1: {
        "id": 1,
        "title": "Slide Python cơ bản",
        "link": "https://example.com/python-basic",
        "category": "python"
    },
    2: {
        "id": 2,
        "title": "Bài tập HTML CSS",
        "link": "https://example.com/html-css-exercise",
        "category": "frontend"
    }
}