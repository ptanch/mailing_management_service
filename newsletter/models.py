from django.utils import timezone

from django.db import models


class Recipient(models.Model):
    """Класс для представления получателя рассылки"""

    email = models.EmailField(
        unique=True, verbose_name="Почта", help_text="Введите почту"
    )
    full_name = models.CharField(
        max_length=300, verbose_name="Ф.И.О", help_text="Введите полное Ф.И.О."
    )
    comment = models.TextField(
        blank=True,
        null=True,
        verbose_name="Комментарий",
        help_text="Введите комментарий",
    )

    class Meta:
        """Описание параметров модели получателя рассылки"""

        verbose_name = "Получатель"
        verbose_name_plural = "Получатели"

    def __str__(self):
        return f"{self.full_name} <{self.email}>"


class Message(models.Model):
    """Класс для представления сообщения"""

    subject = models.CharField(
        max_length=100, verbose_name="Тема письма", help_text="Введите тему письма"
    )
    body = models.TextField(
        blank=True, verbose_name="Тело письма", help_text="Введите тело письма"
    )

    class Meta:
        """Описание параметров модели сообщения"""

        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"

    def __str__(self):
        return self.subject


class Mailing(models.Model):
    """Класс для представления рассылки"""

    STATUS_CHOICES = [
        ("created", "Создана"),
        ("running", "Запущена"),
        ("finished", "Завершена"),
    ]

    start_datetime = models.DateTimeField(
        default=timezone.now, verbose_name="Дата и время первой отправки"
    )
    end_datetime = models.DateTimeField(
        blank=True, null=True, verbose_name="Дата и время окончания отправки"
    )
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default="created",
        verbose_name="Статус отправки сообщения",
    )
    message = models.ForeignKey(
        "Message",
        on_delete=models.SET_NULL,
        verbose_name="Сообщение",
        blank=True,
        null=True,
    )
    recipients = models.ManyToManyField(
        "Recipient",
        verbose_name="Получатель рассылки",
        help_text="Выберите получателя рассылки",
    )

    class Meta:
        """Описание параметров модели рассылки"""

        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"

    def __str__(self):
        return f"{self.message.subject if self.message else 'Без сообщения'} ({self.get_status_display()})"
