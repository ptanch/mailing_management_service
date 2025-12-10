from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .forms import RecipientForm, MessageForm
from .models import Recipient, Message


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
