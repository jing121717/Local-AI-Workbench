import shutil
from pathlib import Path

from fastapi import UploadFile
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.repositories.knowledge_repository import KnowledgeRepository


class KnowledgeService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repository = KnowledgeRepository(db)

    def list_documents(self, user_id: int):
        return self.repository.list_by_user(user_id)

    def save_pdf(self, user_id: int, file: UploadFile):
        from langchain_community.document_loaders import PyPDFLoader
        from backend.app.services.rag_service import rag_service
        
        destination = settings.upload_path / f"user_{user_id}"
        destination.mkdir(parents=True, exist_ok=True)
        file_path = destination / file.filename
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        loader = PyPDFLoader(str(file_path))
        pages = loader.load()
        text = "\n".join(page.page_content for page in pages)
        preview = text[:400]
        document = self.repository.create(
            user_id=user_id,
            title=Path(file.filename).stem,
            original_name=file.filename,
            file_path=str(file_path),
            content_preview=preview,
        )
        rag_service.index_document(user_id, document.id, text, document.title)
        return document
