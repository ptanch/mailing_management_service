from django.core.mail import send_mail
from django.core.management.base import BaseCommand, CommandError
from newsletter.models import Mailing, Attempt
from django.utils import timezone


class Command(BaseCommand):
    help = "Запустить рассылку вручную по ID"

    def add_arguments(self, parser):
        parser.add_argument("mailing_id", type=int)

    def handle(self, *args, **options):
        mailing_id = options["mailing_id"]

        try:
            mailing = Mailing.objects.get(pk=mailing_id)
        except Mailing.DoesNotExist:
            raise CommandError("Рассылка не найдена")

        if mailing.message is None:
            raise CommandError("У рассылки отсутствует сообщение")

        if mailing.recipients.count() == 0:
            raise CommandError("У рассылки нет получателей")

        if mailing.status == "finished":
            raise CommandError("Рассылка уже завершена")

        if mailing.status == "running":
            raise CommandError("Рассылка уже запущена")

        mailing.status = "running"
        mailing.start_time = timezone.now()
        mailing.save()

        for recipient in mailing.recipients.all():
            try:
                result = send_mail(
                    subject=mailing.message.subject,
                    message=mailing.message.body,
                    from_email="admin@example.com",
                    recipient_list=[recipient.email],
                )
                if result == 1:
                    Attempt.objects.create(
                        mailing=mailing,
                        status="success",
                        server_response="Письмо успешно отправлено."
                    )
                else:
                    Attempt.objects.create(
                        mailing=mailing,
                        status="failed",
                        server_response="Письмо не было отправлено (send_mail вернул 0)."
                    )

            except Exception as e:
                Attempt.objects.create(
                    mailing=mailing,
                    status="failed",
                    server_response=str(e),
                )

        mailing.status = "finished"
        mailing.end_time = timezone.now()
        mailing.save()

        self.stdout.write(self.style.SUCCESS("Рассылка завершена"))
