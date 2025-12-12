from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Класс для представления пользователя"""

    ROLE_CHOICES = (
        ("user", "User"),
        ("manager", "Manager"),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="user"
    )

    is_email_verified = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.username
