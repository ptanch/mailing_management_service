from django import forms
from .models import Recipient, Message, Mailing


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


class MailingForm(forms.ModelForm):
    """Форма для создания и редактирования рассылок"""

    class Meta:
        model = Mailing
        fields = ["start_time", "end_time", "message", "recipients"]
        widgets = {
            "start_time": forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
            "end_time": forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
            "message": forms.Select(attrs={"class": "form-control"}),
            "recipients": forms.SelectMultiple(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        if user:
            if user.groups.filter(name="Managers").exists():
                self.fields["recipients"].queryset = Recipient.objects.all()
                self.fields["message"].queryset = Message.objects.all()
            else:
                self.fields["recipients"].queryset = Recipient.objects.filter(owner=user)
                self.fields["message"].queryset = Message.objects.filter(owner=user)

    def clean_recipients(self):
        recipients = self.cleaned_data.get("recipients")
        if not recipients:
            raise forms.ValidationError("У рассылки должен быть хотя бы один получатель.")
        return recipients
