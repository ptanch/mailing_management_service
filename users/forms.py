from django.contrib.auth.forms import UserCreationForm
from django import forms
from users.mixins import StyleFormMixin
from users.models import User


class UserRegisterForm(StyleFormMixin, UserCreationForm):
    """Регистрация пользователя"""
    class Meta:
        model = User
        fields = ("email", "password1", "password2")


class UserProfileForm(StyleFormMixin, forms.ModelForm):
    """Редактирование профиля"""
    class Meta:
        model = User
        fields = ("email", "avatar", "phone", "country")
