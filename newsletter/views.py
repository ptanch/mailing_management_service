from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Recipient


class RecipientListView(ListView):
    """Список получателей"""
    model = Recipient
    template_name = "newsletter/recipient_list.html"
    context_object_name = "recipients"


class RecipientDetailView(DetailView):
    """Просмотр одного получателя"""
    model = Recipient
    template_name = "newsletter/recipient_detail.html"
    context_object_name = "recipient"


class RecipientCreateView(CreateView):
    """Создание получателя"""
    model = Recipient
    fields = ["email", "full_name", "comment"]
    template_name = "newsletter/recipient_form.html"
    success_url = reverse_lazy("newsletter:recipient_list")


class RecipientUpdateView(UpdateView):
    """Редактирование получателя"""
    model = Recipient
    fields = ["email", "full_name", "comment"]
    template_name = "newsletter/recipient_form.html"
    success_url = reverse_lazy("newsletter:recipient_list")


class RecipientDeleteView(DeleteView):
    """Удаление получателя"""
    model = Recipient
    template_name = "newsletter/recipient_confirm_delete.html"
    success_url = reverse_lazy("newsletter:recipient_list")
