from django.contrib import admin
from .models import Recipient, Mailing, Message, Attempt


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    """Админ-панель для управления получателями рассылок"""
    list_display = ("id", "full_name", "email", "comment")
    search_fields = ("email", "full_name")
    ordering = ("id",)


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    """Админ-панель для управления сообщениями"""
    list_display = ("id", "subject")
    search_fields = ("subject",)
    ordering = ("id",)


@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    """Админ-панель для управления рассылками"""
    list_display = (
        "id",
        "message",
        "start_time",
        "end_time",
        "status",
    )
    list_filter = ("status",)
    search_fields = ("message__subject",)
    ordering = ("id",)
    filter_horizontal = ("recipients",)


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    """Админ-панель для просмотра попыток отправки сообщений"""
    list_display = (
        "id",
        "mailing",
        "status",
        "attempt_time",
        "server_response",
    )
    list_filter = ("status", "mailing")
    search_fields = ("server_response", "mailing__message__subject")
    ordering = ("-attempt_time",)
