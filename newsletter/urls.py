from django.urls import path
from django.views.decorators.cache import cache_page

from .apps import NewsletterConfig
from .views import (
    RecipientListView,
    RecipientDetailView,
    RecipientCreateView,
    RecipientUpdateView,
    RecipientDeleteView,
    MessageListView,
    MessageDetailView,
    MessageCreateView,
    MessageUpdateView,
    MessageDeleteView,
    MailingListView,
    MailingCreateView,
    MailingDetailView,
    MailingUpdateView,
    MailingDeleteView,
    MailingRunView,
    HomePageView,
    AttemptListView, MailingReportView,
)

app_name = NewsletterConfig.name

urlpatterns = [
    path("", cache_page(60 * 15)(HomePageView.as_view()), name="home"),
    path("recipients/", cache_page(60 * 15)(RecipientListView.as_view()), name="recipient_list"),
    path(
        "recipients/<int:pk>/", cache_page(60 * 15)(RecipientDetailView.as_view()), name="recipient_detail"
    ),
    path("recipients/create/", RecipientCreateView.as_view(), name="recipient_create"),
    path(
        "recipients/<int:pk>/update/",
        RecipientUpdateView.as_view(),
        name="recipient_update",
    ),
    path(
        "recipients/<int:pk>/delete/",
        RecipientDeleteView.as_view(),
        name="recipient_delete",
    ),
    path("messages/", cache_page(60 * 15)(MessageListView.as_view()), name="message_list"),
    path("messages/create/", MessageCreateView.as_view(), name="message_create"),
    path("messages/<int:pk>/", cache_page(60 * 15)(MessageDetailView.as_view()), name="message_detail"),
    path(
        "messages/<int:pk>/update/", MessageUpdateView.as_view(), name="message_update"
    ),
    path(
        "messages/<int:pk>/delete/", MessageDeleteView.as_view(), name="message_delete"
    ),
    path("mailings/", cache_page(60 * 15)(MailingListView.as_view()), name="mailing_list"),
    path("mailings/create/", MailingCreateView.as_view(), name="mailing_create"),
    path("mailings/<int:pk>/", cache_page(60 * 15)(MailingDetailView.as_view()), name="mailing_detail"),
    path(
        "mailings/<int:pk>/update/", MailingUpdateView.as_view(), name="mailing_update"
    ),
    path(
        "mailings/<int:pk>/delete/", MailingDeleteView.as_view(), name="mailing_delete"
    ),
    path("<int:pk>/run/", MailingRunView.as_view(), name="run"),
    path("attempts/", cache_page(60 * 15)(AttemptListView.as_view()), name="attempt_list"),
    path("mailings/<int:pk>/report/", cache_page(60 * 15)(MailingReportView.as_view()), name="mailing_report"),
]
