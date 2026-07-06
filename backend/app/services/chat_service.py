from sqlalchemy.orm import Session

from backend.app.repositories.chat_repository import ChatRepository


class ChatService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repository = ChatRepository(db)

    def create_session(self, user_id: int, title: str):
        return self.repository.create_session(user_id, title)

    def list_sessions(self, user_id: int):
        return self.repository.list_sessions(user_id)

    def rename_session(self, user_id: int, session_id: int, title: str):
        session = self.repository.get_session(user_id, session_id)
        if not session:
            return None
        return self.repository.rename_session(session, title)

    def delete_session(self, user_id: int, session_id: int) -> bool:
        session = self.repository.get_session(user_id, session_id)
        if not session:
            return False
        self.repository.delete_session(session)
        return True

    def list_messages(self, user_id: int, session_id: int):
        session = self.repository.get_session(user_id, session_id)
        if not session:
            return None
        return self.repository.list_messages(session_id)

    def stream_chat(self, user_id: int, session_id: int | None, message: str):
        from backend.app.services.rag_service import rag_service
        
        session = self.repository.get_session(user_id, session_id) if session_id else None
        if session is None:
            session = self.repository.create_session(user_id, title=message[:20] or "新会话")

        self.repository.create_message(session.id, "user", message)
        yield {"event": "metadata", "data": {"session_id": session.id, "session_title": session.title}}

        answer_parts: list[str] = []
        last_sources = []
        for item in rag_service.stream_answer(user_id, message):
            if item["event"] == "token":
                answer_parts.append(item["data"]["content"])
            if item["event"] == "metadata":
                last_sources = item["data"].get("sources", [])
            yield item

        self.repository.create_message(session.id, "assistant", "".join(answer_parts))
        yield {"event": "sources", "data": {"sources": last_sources}}
