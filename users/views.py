from django.contrib.auth import login
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin

from users.forms import UserRegisterForm, UserProfileForm
from users.models import User


class UserCreateView(CreateView):
    """Создание пользователя"""
    model = User
    form_class = UserRegisterForm
    template_name = "users/login.html"
    success_url = reverse_lazy("newsletter:home")

    def form_valid(self, form):
        """Валидация формы"""
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)


class UserProfileView(LoginRequiredMixin, TemplateView):
    """Просмотр пользователя"""
    template_name = "users/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["user_obj"] = self.request.user
        return context


class UserUpdateView(LoginRequiredMixin, UpdateView):
    """Редактирование пользователя"""
    model = User
    form_class = UserProfileForm
    template_name = "users/login.html"
    success_url = reverse_lazy("users:profile")

    def get_object(self, queryset=None):
        return self.request.user
