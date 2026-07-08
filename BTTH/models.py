from sqlalchemy import Column, Integer, String
from database import Base
class DocumentModel(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), index=True)
    link = Column(String(500))
    category = Column(String(100))