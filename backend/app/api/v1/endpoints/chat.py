import json

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from backend.app.api.deps import get_current_user, get_db, rate_limit
from backend.app.schemas.chat import (
    ChatStreamRequest,
    CreateSessionRequest,
    RenameSessionRequest,
    SessionResponse,
)
from backend.app.services.chat_service import ChatService


router = APIRouter()


def format_sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


@router.get("/sessions", response_model=list[SessionResponse])
def list_sessions(
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return ChatService(db).list_sessions(user.id)


@router.post("/sessions", response_model=SessionResponse)
def create_session(
    payload: CreateSessionRequest,
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return ChatService(db).create_session(user.id, payload.title)


@router.patch("/sessions/{session_id}", response_model=SessionResponse)
def rename_session(
    session_id: int,
    payload: RenameSessionRequest,
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = ChatService(db).rename_session(user.id, session_id, payload.title)
    if not session:
        raise HTTPException(status_code=404, detail="会话不存在")
    return session


@router.delete("/sessions/{session_id}")
def delete_session(
    session_id: int,
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    deleted = ChatService(db).delete_session(user.id, session_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="会话不存在")
    return {"success": True}


@router.get("/sessions/{session_id}/messages")
def list_messages(
    session_id: int,
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    result = ChatService(db).list_messages(user.id, session_id)
    if result is None:
        raise HTTPException(status_code=404, detail="会话不存在")
    return result


@router.post("/stream")
def chat_stream(
    payload: ChatStreamRequest,
    _: bool = Depends(rate_limit),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ChatService(db)

    def event_generator():
        for item in service.stream_chat(user.id, payload.session_id, payload.message):
            yield format_sse(item["event"], item["data"])

    return StreamingResponse(event_generator(), media_type="text/event-stream")
