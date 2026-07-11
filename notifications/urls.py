from django.urls import path

from .views import (
    MyNotificationsView,
    UnreadNotificationsView,
    MarkNotificationReadView,
    MarkAllNotificationsReadView,
)


urlpatterns = [
    path(
        "",
        MyNotificationsView.as_view(),
        name="my-notifications"
    ),

    path(
        "unread/",
        UnreadNotificationsView.as_view(),
        name="unread-notifications"
    ),

    path(
        "<int:pk>/read/",
        MarkNotificationReadView.as_view(),
        name="mark-notification-read"
    ),

    path(
        "read-all/",
        MarkAllNotificationsReadView.as_view(),
        name="mark-all-notifications-read"
    ),
]