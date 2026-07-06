from sqlalchemy.orm import Session

from backend.app.models.knowledge import KnowledgeDocument


class KnowledgeRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(
        self,
        user_id: int,
        title: str,
        original_name: str,
        file_path: str,
        content_preview: str,
        status: str = "indexed",
    ) -> KnowledgeDocument:
        document = KnowledgeDocument(
            user_id=user_id,
            title=title,
            original_name=original_name,
            file_path=file_path,
            content_preview=content_preview,
            status=status,
        )
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        return document

    def list_by_user(self, user_id: int) -> list[KnowledgeDocument]:
        return (
            self.db.query(KnowledgeDocument)
            .filter(KnowledgeDocument.user_id == user_id)
            .order_by(KnowledgeDocument.created_at.desc())
            .all()
        )
