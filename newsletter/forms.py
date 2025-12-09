from django import forms
from .models import Recipient, Message


class RecipientForm(forms.ModelForm):
    """Форма для создания и редактирования получателя рассылки"""
    class Meta:
        model = Recipient
        fields = ["email", "full_name", "comment"]

        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "full_name": forms.TextInput(attrs={"class": "form-control"}),
            "comment": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }


class MessageForm(forms.ModelForm):
    """Форма для создания и редактирования сообщений"""
    class Meta:
        model = Message
        fields = ["subject", "body"]

        widgets = {
            "subject": forms.TextInput(attrs={"class": "form-control"}),
            "body": forms.Textarea(attrs={"class": "form-control", "rows": 6}),
        }
