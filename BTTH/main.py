from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from schemas import DocumentUpdate
import services

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.put("/documents/{document_id}", status_code=status.HTTP_200_OK)
def update_document(document_id: int, payload: DocumentUpdate, db: Session = Depends(get_db)):
    return services.update_document_service(db=db, document_id=document_id, payload=payload)

@app.delete("/documents/{document_id}", status_code=status.HTTP_200_OK)
def delete_document(document_id: int, db: Session = Depends(get_db)):
    return services.delete_document_service(db=db, document_id=document_id)