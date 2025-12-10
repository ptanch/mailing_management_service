from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views import View
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .forms import RecipientForm, MessageForm, MailingForm
from .models import Recipient, Message, Mailing


#  -- Работа с моделью Recipient --
class RecipientListView(ListView):
    """Список получателей"""

    model = Recipient
    template_name = "recipient/recipient_list.html"
    context_object_name = "recipients"


class RecipientDetailView(DetailView):
    """Просмотр одного получателя"""

    model = Recipient
    template_name = "recipient/recipient_detail.html"
    context_object_name = "recipient"


class RecipientCreateView(CreateView):
    """Создание получателя"""

    model = Recipient
    form_class = RecipientForm
    template_name = "recipient/recipient_form.html"
    success_url = reverse_lazy("newsletter:recipient_list")


class RecipientUpdateView(UpdateView):
    """Редактирование получателя"""

    model = Recipient
    form_class = RecipientForm
    template_name = "recipient/recipient_form.html"
    success_url = reverse_lazy("newsletter:recipient_list")


class RecipientDeleteView(DeleteView):
    """Удаление получателя"""

    model = Recipient
    template_name = "recipient/recipient_confirm_delete.html"
    success_url = reverse_lazy("newsletter:recipient_list")


#  -- Работа с моделью Message --
class MessageListView(ListView):
    """Список сообщений"""

    model = Message
    template_name = "messages/message_list.html"
    context_object_name = "messages"


class MessageDetailView(DetailView):
    """Просмотр одного сообщения"""

    model = Message
    template_name = "messages/message_detail.html"
    context_object_name = "message"


class MessageCreateView(CreateView):
    """Создание сообщения"""

    model = Message
    form_class = MessageForm
    template_name = "messages/message_form.html"
    success_url = reverse_lazy("newsletter:message_list")


class MessageUpdateView(UpdateView):
    """Редактирование сообщения"""

    model = Message
    form_class = MessageForm
    template_name = "messages/message_form.html"
    success_url = reverse_lazy("newsletter:message_list")


class MessageDeleteView(DeleteView):
    """Удаление сообщения"""

    model = Message
    template_name = "messages/message_confirm_delete.html"
    success_url = reverse_lazy("newsletter:message_list")


#  -- Работа с моделью Mailing --
class MailingListView(ListView):
    """Список рассылок"""

    model = Mailing
    template_name = "mailings/mailing_list.html"
    context_object_name = "mailings"


class MailingDetailView(DetailView):
    """Просмотр одной рассылки"""

    model = Mailing
    template_name = "mailings/mailing_detail.html"
    context_object_name = "mailing"


class MailingCreateView(CreateView):
    """Создание рассылки"""

    model = Mailing
    form_class = MailingForm
    template_name = "mailings/mailing_form.html"
    success_url = reverse_lazy("newsletter:mailing_list")


class MailingUpdateView(UpdateView):
    """Редактирование рассылки"""

    model = Mailing
    form_class = MailingForm
    template_name = "mailings/mailing_form.html"
    success_url = reverse_lazy("newsletter:mailing_list")


class MailingDeleteView(DeleteView):
    """Удаление рассылки"""

    model = Mailing
    template_name = "mailings/mailing_confirm_delete.html"
    success_url = reverse_lazy("newsletter:mailing_list")
