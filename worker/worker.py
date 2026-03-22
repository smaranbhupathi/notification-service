import json
import os
import time
import pika
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")
RABBITMQ_URL = os.getenv("RABBITMQ_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


def send_email(notification_id: int, db):
    # TODO: integrate with SendGrid / SES
    print(f"[EMAIL] Sending email for notification {notification_id}")


def send_sms(notification_id: int, db):
    # TODO: integrate with Twilio
    print(f"[SMS] Sending SMS for notification {notification_id}")


def send_push(notification_id: int, db):
    # TODO: integrate with FCM / APNs
    print(f"[PUSH] Sending push notification for notification {notification_id}")


HANDLERS = {
    "email": send_email,
    "sms": send_sms,
    "push": send_push,
}


def process_message(ch, method, properties, body):
    data = json.loads(body)
    notification_id = data["id"]
    channel = data["channel"]

    db = SessionLocal()
    try:
        handler = HANDLERS.get(channel)
        if handler:
            handler(notification_id, db)

        db.execute(
            text("UPDATE notifications SET status='sent' WHERE id=:id"),
            {"id": notification_id},
        )
        db.commit()
        print(f"[Worker] Notification {notification_id} marked as sent")
        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:
        print(f"[Worker] Failed to process notification {notification_id}: {e}")
        db.execute(
            text("UPDATE notifications SET status='failed' WHERE id=:id"),
            {"id": notification_id},
        )
        db.commit()
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)

    finally:
        db.close()


def main():
    while True:
        try:
            connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
            channel = connection.channel()
            channel.queue_declare(queue="notifications", durable=True)
            channel.basic_qos(prefetch_count=1)  # process one at a time
            channel.basic_consume(queue="notifications", on_message_callback=process_message)
            print("[Worker] Ready. Waiting for messages...")
            channel.start_consuming()
        except Exception as e:
            print(f"[Worker] Connection error: {e}. Retrying in 5s...")
            time.sleep(5)


if __name__ == "__main__":
    main()
