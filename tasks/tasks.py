from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_welcome_email(email):

    send_mail(
        subject='Добро пожаловать в Blog API!',
        message='Спасибо за регистрацию в нашем Blog API!',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )

    return f'Email отправлен: {email}'



import logging

logger = logging.getLogger(__name__)


@shared_task
def every_five_minutes():

    logger.info('Celery Beat работает! Прошло 5 минут.')