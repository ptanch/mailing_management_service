from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.contrib import messages
from django.views import View
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView,
)

from .forms import RecipientForm, MessageForm, MailingForm
from .mixins import (
    OwnerOrManagerPermissionMixin,
    OwnerOrManagerQuerysetMixin,
    MailingAccessMixin,
)
from .models import Recipient, Message, Mailing, Attempt


#  -- Работа с моделью Recipient --
class RecipientListView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, ListView):
    """Список получателей"""

    model = Recipient
    template_name = "recipient/recipient_list.html"
    context_object_name = "recipients"


class RecipientDetailView(
    LoginRequiredMixin, OwnerOrManagerPermissionMixin, DetailView
):
    """Просмотр одного получателя"""

    model = Recipient
    template_name = "recipient/recipient_detail.html"
    context_object_name = "recipient"


class RecipientCreateView(LoginRequiredMixin, CreateView):
    """Создание получателя"""

    model = Recipient
    form_class = RecipientForm
    template_name = "recipient/recipient_form.html"
    success_url = reverse_lazy("newsletter:recipient_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class RecipientUpdateView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, UpdateView):
    """Редактирование получателя"""

    model = Recipient
    form_class = RecipientForm
    template_name = "recipient/recipient_form.html"
    success_url = reverse_lazy("newsletter:recipient_list")

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return Recipient.objects.all()
        return Recipient.objects.filter(owner=user)


class RecipientDeleteView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, DeleteView):
    """Удаление получателя"""

    model = Recipient
    template_name = "recipient/recipient_confirm_delete.html"
    success_url = reverse_lazy("newsletter:recipient_list")


#  -- Работа с моделью Message --
class MessageListView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, ListView):
    """Список сообщений"""

    model = Message
    template_name = "messages/message_list.html"
    context_object_name = "messages"


class MessageDetailView(LoginRequiredMixin, OwnerOrManagerPermissionMixin, DetailView):
    """Просмотр одного сообщения"""

    model = Message
    template_name = "messages/message_detail.html"
    context_object_name = "message"


class MessageCreateView(LoginRequiredMixin, CreateView):
    """Создание сообщения"""

    model = Message
    form_class = MessageForm
    template_name = "messages/message_form.html"
    success_url = reverse_lazy("newsletter:message_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class MessageUpdateView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, UpdateView):
    """Редактирование сообщения"""

    model = Message
    form_class = MessageForm
    template_name = "messages/message_form.html"
    success_url = reverse_lazy("newsletter:message_list")


class MessageDeleteView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, DeleteView):
    """Удаление сообщения"""

    model = Message
    template_name = "messages/message_confirm_delete.html"
    success_url = reverse_lazy("newsletter:message_list")


#  -- Работа с моделью Mailing --
class MailingListView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, ListView):
    """Список рассылок"""

    model = Mailing
    template_name = "mailings/mailing_list.html"
    context_object_name = "mailings"


class MailingDetailView(LoginRequiredMixin, OwnerOrManagerPermissionMixin, DetailView):
    """Просмотр одной рассылки"""

    model = Mailing
    template_name = "mailings/mailing_detail.html"
    context_object_name = "mailing"

    def get_object(self, queryset=None):
        """
        Возвращает объект рассылки и автоматически обновляет его статус
        при каждом просмотре страницы детали рассылки.
        """

        obj = super().get_object(queryset)
        obj.update_status()
        return obj

    def get_context_data(self, **kwargs):
        """Логика прав доступа"""
        context = super().get_context_data(**kwargs)

        mailing = self.object
        user = self.request.user

        context["can_run_mailing"] = (
                mailing.owner == user
                or user.groups.filter(name="Managers").exists()
        )

        context["can_edit_mailing"] = mailing.owner == user

        return context


class MailingCreateView(LoginRequiredMixin, CreateView):
    """Создание рассылки"""

    model = Mailing
    form_class = MailingForm
    template_name = "mailings/mailing_form.html"
    success_url = reverse_lazy("newsletter:mailing_list")

    def get_form_kwargs(self):
        """Передаём пользователя в форму для фильтрации queryset"""
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        # сохранение объекта
        self.object = form.save(commit=False)
        self.object.owner = self.request.user
        self.object.save()
        form.save_m2m()

        return super().form_valid(form)


class MailingUpdateView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, UpdateView):
    """Редактирование рассылки"""

    model = Mailing
    form_class = MailingForm
    template_name = "mailings/mailing_form.html"
    success_url = reverse_lazy("newsletter:mailing_list")


class MailingDeleteView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, DeleteView):
    """Удаление рассылки"""

    model = Mailing
    template_name = "mailings/mailing_confirm_delete.html"
    success_url = reverse_lazy("newsletter:mailing_list")


class MailingRunView(LoginRequiredMixin, MailingAccessMixin, View):
    """
    Представление, позволяющее вручную запустить процесс отправки рассылки.
    Обрабатывает проверку корректности данных, меняет статус рассылки,
    инициирует отправку писем всем выбранным получателям и фиксирует
    результат каждой попытки отправки.
    """

    def post(self, request, pk):
        """Обрабатывает POST-запрос на запуск рассылки вручную"""

        mailing = self.get_mailing()

        if mailing.message is None:
            messages.error(request, "У рассылки отсутствует сообщение.")
            return redirect("newsletter:mailing_detail", pk=pk)

        if mailing.recipients.count() == 0:
            messages.error(request, "У рассылки нет получателей.")
            return redirect("newsletter:mailing_detail", pk=pk)

        if mailing.status == "finished":
            messages.error(request, "Рассылка уже завершена.")
            return redirect("newsletter:mailing_detail", pk=pk)

        if mailing.status == "running":
            messages.error(request, "Рассылка уже запущена.")
            return redirect("newsletter:mailing_detail", pk=pk)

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

                #  send_mail == количество отправленных писем
                if result == 1:
                    Attempt.objects.create(
                        mailing=mailing,
                        status="success",
                        server_response="Письмо успешно отправлено.",
                    )
                else:
                    Attempt.objects.create(
                        mailing=mailing,
                        status="failed",
                        server_response="Письмо не было отправлено (send_mail вернул 0).",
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

        messages.success(request, "Рассылка успешно отправлена вручную.")
        return redirect("newsletter:mailing_detail", pk=pk)


class HomePageView(LoginRequiredMixin, TemplateView):
    """
    Главная страница приложения «Рассылки».
    Отображает общую статистику:
    - количество всех рассылок;
    - количество активных рассылок;
    - количество уникальных получателей.
    """

    login_url = "users:login"
    template_name = "newsletter/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user
        now = timezone.now()

        if user.groups.filter(name="Managers").exists():
            context["mailing_total"] = Mailing.objects.count()
            context["mailing_active"] = Mailing.objects.filter(
                start_time__lte=now,
                end_time__gte=now,
                status="running",
            ).count()

            #  Количество уникальных получателей
            context["recipients_total"] = Recipient.objects.count()
        else:
            context["mailing_total"] = Mailing.objects.filter(owner=user).count()
            context["mailing_active"] = Mailing.objects.filter(
                owner=user,
                start_time__lte=now,
                end_time__gte=now,
                status="running",
            ).count()
            context["recipients_total"] = Recipient.objects.filter(owner=user).count()

        return context


class AttemptListView(LoginRequiredMixin, ListView):
    """Список попыток рассылок"""

    model = Attempt
    template_name = "attempts/attempt_list.html"
    context_object_name = "attempts"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset().select_related('mailing')

        user = self.request.user

        if user.is_superuser or user.groups.filter(name='managers').exists():
            return qs

        return qs.filter(mailing__owner=user)


class MailingReportView(LoginRequiredMixin, OwnerOrManagerQuerysetMixin, DetailView):
    model = Mailing
    template_name = 'newsletter/mailing_report.html'
    context_object_name = 'mailing'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        attempts = self.object.attempt_set.all().order_by('-attempt_time')

        context['attempts'] = attempts
        context['total_attempts'] = attempts.count()
        context['success_count'] = attempts.filter(status='success').count()
        context['error_count'] = attempts.filter(status='error').count()
        context['last_attempt'] = attempts.first()

        return context
