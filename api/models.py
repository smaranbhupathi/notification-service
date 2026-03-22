import enum
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
from sqlalchemy.sql import func
from database import Base


class ChannelEnum(str, enum.Enum):
    email = "email"
    sms = "sms"
    push = "push"


class StatusEnum(str, enum.Enum):
    pending = "pending"
    queued = "queued"
    sent = "sent"
    failed = "failed"


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    channel = Column(Enum(ChannelEnum), nullable=False)
    recipient = Column(String, nullable=False)   # email address / phone / device token
    subject = Column(String, nullable=True)      # used for email
    message = Column(Text, nullable=False)
    status = Column(Enum(StatusEnum), default=StatusEnum.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
