from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from schemas import DocumentUpdate
from models import DocumentModel

def update_document_service(db: Session, document_id: int, payload: DocumentUpdate):
    db_document = db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
    
    if not db_document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tài liệu học tập không tồn tại"
        )
    
    for key, value in payload.model_dump().items():
        setattr(db_document, key, value)
        
    db.commit()
    db.refresh(db_document)
    
    return {
        "message": "Cập nhật tài liệu học tập thành công",
        "data": {
            "id": db_document.id,
            "title": db_document.title,
            "link": db_document.link,
            "category": db_document.category
        }
    }

def delete_document_service(db: Session, document_id: int):
    db_document = db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
    
    if not db_document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tài liệu học tập không tồn tại"
        )
    deleted_data = {
        "id": db_document.id,
        "title": db_document.title,
        "link": db_document.link,
        "category": db_document.category
    }
    db.delete(db_document)
    db.commit()
    return {
        "message": "Xóa tài liệu học tập thành công",
        "data": deleted_data
    }