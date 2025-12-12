from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from newsletter.models import Recipient, Message, Mailing
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = "Создание группы 'Менеджеры' и назначения прав доступа к просмотру"

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name="Managers")

        models_and_perms = [
            (Recipient, "view_all_recipients"),
            (Message, "view_all_messages"),
            (Mailing, "view_all_mailings"),
        ]

        for model, codename in models_and_perms:
            try:
                perm = Permission.objects.get(codename=codename)
                group.permissions.add(perm)
            except Permission.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Permission {codename} not found for {model.__name__}"))

        self.stdout.write(self.style.SUCCESS("Group 'Managers' created/updated"))
