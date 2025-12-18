from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404

from newsletter.models import Mailing


class OwnerOrManagerQuerysetMixin:
    """
    Предотвращение доступа к чужим объектам,
    Контролируемая ошибка 404, если объект не найден
    """

    def get_queryset(self):
        user = self.request.user
        qs = super().get_queryset()

        if user.groups.filter(name="Managers").exists():
            return qs

        return qs.filter(owner=user)


class OwnerOrManagerPermissionMixin:
    """
    Разрешает доступ только владельцу объекта или менеджеру,
    используется для DetailView / UpdateView / DeleteView
    """

    def has_object_permission(self, obj):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return True
        return obj.owner == user

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if not self.has_object_permission(obj):
            raise PermissionDenied("У вас нет прав доступа к этому объекту.")
        return super().dispatch(request, *args, **kwargs)


class MailingAccessMixin:
    """Проверка прав доступа"""
    model = Mailing

    def get_mailing(self):
        qs = Mailing.objects.all()
        if not self.request.user.groups.filter(name="Managers").exists():
            qs = qs.filter(owner=self.request.user)
        return get_object_or_404(qs, pk=self.kwargs["pk"])
