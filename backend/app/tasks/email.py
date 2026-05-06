from app.core.celery import celery_app
from app.services.email_service import EmailService
from app.core.config import Settings
import asyncio

settings = Settings()

email = EmailService(
    smtp_email=settings.SMTP_USER,
    smtp_host=settings.SMTP_HOST,
    smtp_password=settings.SMTP_PASSWORD,
    smtp_port = settings.SMTP_PORT
)

@celery_app.task
def send_email(to,message,subject):
    asyncio.run(
        email.send_email(
            to,
            subject=subject,
            body=message
        )
    )
