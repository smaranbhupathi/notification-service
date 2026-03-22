from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional


class Channel(str, Enum):
    email = "email"
    sms = "sms"
    push = "push"


class NotificationCreate(BaseModel):
    user_id: str
    channel: Channel
    recipient: str
    subject: Optional[str] = None
    message: str


class NotificationResponse(BaseModel):
    id: int
    user_id: str
    channel: Channel
    recipient: str
    subject: Optional[str]
    message: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
