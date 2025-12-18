from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from django.contrib.auth import views as auth_views

from users.apps import UsersConfig
from users.views import UserCreateView, UserProfileView, UserUpdateView

app_name = UsersConfig.name

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(
        template_name="users/login.html"
    ), name="login"),

    path("logout/", auth_views.LogoutView.as_view(next_page='newsletter:home'), name="logout"),

    path("register/", UserCreateView.as_view(), name="register"),

    path("profile/", UserProfileView.as_view(), name="profile"),
    path("profile/edit/", UserUpdateView.as_view(), name="profile_edit"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
