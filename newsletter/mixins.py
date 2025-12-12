from django.shortcuts import get_object_or_404, redirect
from django.core.exceptions import PermissionDenied

class OwnerOrManagerMixin:
    """
    Предоставляет доступ, если пользователь — владелец объекта или имеет роль manager.
    Требует, чтобы view имел attribute model и использовал self.get_object() / get_queryset().
    """

    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def user_is_manager(self):
        return getattr(self.request.user, "role", None) == "manager" or self.request.user.groups.filter(name="Managers").exists()

    def user_is_owner(self, obj):
        return obj.owner_id == getattr(self.request.user, "id", None)
