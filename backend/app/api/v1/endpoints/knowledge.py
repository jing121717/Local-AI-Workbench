from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.app.api.deps import get_current_user, get_db, rate_limit
from backend.app.schemas.knowledge import KnowledgeDocumentResponse
from backend.app.services.knowledge_service import KnowledgeService


router = APIRouter()


@router.get("/documents", response_model=list[KnowledgeDocumentResponse])
def list_documents(
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return KnowledgeService(db).list_documents(user.id)


@router.post("/upload", response_model=KnowledgeDocumentResponse)
def upload_pdf(
    file: UploadFile = File(...),
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="仅支持上传 PDF 文件")
    return KnowledgeService(db).save_pdf(user.id, file)
