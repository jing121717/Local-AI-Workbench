from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class CreateSessionRequest(BaseModel):
    title: str = Field(default="新会话", max_length=255)


class RenameSessionRequest(BaseModel):
    title: str = Field(..., max_length=255)


class ChatStreamRequest(BaseModel):
    session_id: Optional[int] = None
    message: str = Field(..., min_length=1)


class SessionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    created_at: datetime
    updated_at: datetime


class MessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    role: str
    content: str
    created_at: datetime
