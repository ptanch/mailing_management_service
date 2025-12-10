from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .forms import RecipientForm
from .models import Recipient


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
