import json
import pika
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import Notification, StatusEnum
from schemas import NotificationCreate, NotificationResponse
from config import settings

router = APIRouter(prefix="/notifications", tags=["notifications"])


def publish_to_queue(notification_id: int, channel: str):
    connection = pika.BlockingConnection(pika.URLParameters(settings.RABBITMQ_URL))
    ch = connection.channel()
    ch.queue_declare(queue="notifications", durable=True)
    ch.basic_publish(
        exchange="",
        routing_key="notifications",
        body=json.dumps({"id": notification_id, "channel": channel}),
        properties=pika.BasicProperties(delivery_mode=2),  # persistent message
    )
    connection.close()


@router.post("/", response_model=NotificationResponse, status_code=201)
def send_notification(payload: NotificationCreate, db: Session = Depends(get_db)):
    notification = Notification(**payload.model_dump(), status=StatusEnum.queued)
    db.add(notification)
    db.commit()
    db.refresh(notification)

    publish_to_queue(notification.id, notification.channel.value)

    return notification


@router.get("/{notification_id}", response_model=NotificationResponse)
def get_notification(notification_id: int, db: Session = Depends(get_db)):
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    return notification


@router.get("/user/{user_id}", response_model=List[NotificationResponse])
def get_user_notifications(user_id: str, db: Session = Depends(get_db)):
    return db.query(Notification).filter(Notification.user_id == user_id).all()
