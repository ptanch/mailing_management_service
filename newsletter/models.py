from django.utils import timezone
from django.core.exceptions import ValidationError

from django.db import models

from config import settings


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

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="recipients",
        verbose_name="Владелец",
        null=True,
        blank=True,
    )

    class Meta:
        """Описание параметров модели получателя рассылки"""

        verbose_name = "Получатель"
        verbose_name_plural = "Получатели"
        permissions = [
            ("view_all_recipients", "Can view all recipients (manager)"),
        ]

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

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="messages",
        verbose_name="Владелец",
        null=True,
        blank=True,
    )

    class Meta:
        """Описание параметров модели сообщения"""

        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        permissions = [
            ("view_all_messages", "Can view all messages (manager)"),
        ]

    def __str__(self):
        return self.subject


class Mailing(models.Model):
    """Класс для представления рассылки"""

    STATUS_CHOICES = [
        ("created", "Создана"),
        ("running", "Запущена"),
        ("finished", "Завершена"),
    ]

    start_time = models.DateTimeField(verbose_name="Дата и время первой отправки")
    end_time = models.DateTimeField(verbose_name="Дата и время окончания отправки")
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

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="mailings",
        verbose_name="Владелец",
        null=True,
        blank=True,
    )

    class Meta:
        """Описание параметров модели рассылки"""

        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        permissions = [
            ("view_all_mailings", "Can view all mailings (manager)"),
            ("disable_mailing", "Can disable mailings (manager)"),
        ]

    def __str__(self):
        return f"{self.message.subject if self.message else 'Без сообщения'} ({self.get_status_display()})"

    def update_status(self):
        now = timezone.now()

        if now < self.start_time:
            new_status = "created"
        elif self.start_time <= now < self.end_time:
            new_status = "running"
        elif now >= self.end_time:
            new_status = "finished"
        else:
            new_status = self.status

        if self.status != new_status:
            self.status = new_status
            self.save(update_fields=["status"])

    def clean(self):
        super().clean()

        if self.start_time >= self.end_time:
            raise ValidationError(
                "Дата начала рассылки должна быть раньше даты окончания."
            )

        if self.start_time < timezone.now():
            raise ValidationError("Дата начала не может быть в прошлом.")

        if not self.message:
            raise ValidationError("Не выбрано сообщение для рассылки.")

        if self.recipients.count() == 0:
            raise ValidationError("Не выбрано ни одного получателя.")


class Attempt(models.Model):
    """Класс для представления попытки отправки сообщения"""

    STATUS_CHOICES = [
        ("success", "Успешно"),
        ("failed", "Не успешно"),
    ]

    attempt_time = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата и время попытки отправки рассылки",
    )

    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, verbose_name="Статус"
    )

    server_response = models.TextField(
        blank=True, null=True, verbose_name="Ответ почтового сервера"
    )

    mailing = models.ForeignKey(
        "Mailing",
        on_delete=models.CASCADE,
        related_name="attempts",
        verbose_name="Рассылка",
    )

    class Meta:
        """Описание параметров модели попытки рассылки"""

        verbose_name = "Попытка рассылки"
        verbose_name_plural = "Попытки рассылок"
        ordering = ("-attempt_time",)

    def __str__(self):
        return f"{self.mailing} — {self.status} ({self.attempt_time:%Y-%m-%d %H:%M})"
