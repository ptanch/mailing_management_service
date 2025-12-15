from django.core.mail import send_mail
from django.utils import timezone
from .models import Attempt


def run_mailing(mailing):
    """Запускает рассылку вручную"""

    now = timezone.now()

    #  Проверка временного окна
    if not (mailing.start_time <= now <= mailing.end_time):
        raise ValueError("Отправка невозможна: текущее время не входит в разрешённый период.")

    #  Получатели
    recipients = mailing.recipients.all()

    for recipient in recipients:
        try:
            send_mail(
                subject=mailing.message.subject,
                message=mailing.message.body,
                from_email="example@gmail.com",
                recipient_list=[recipient.email],
                fail_silently=False,
            )

            #  Успешная попытка
            Attempt.objects.create(
                mailing=mailing,
                recipient=recipient,
                status="success",
            )

        except Exception as e:
            #  Неуспешная попытка
            Attempt.objects.create(
                mailing=mailing,
                recipient=recipient,
                status="failed",
                error_message=str(e),
            )
