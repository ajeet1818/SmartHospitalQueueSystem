from django.urls import path

from .views import (
    CheckInView,
    MyQueueStatusView,
    DoctorQueueView,
    CallNextPatientView,
    CompleteConsultationView,
    UpdateQueuePriorityView,
    ReceptionistQueueView,
    AITriageView,
)

urlpatterns = [
    path(
        "check-in/",
        CheckInView.as_view(),
        name="queue-check-in"
    ),

    path(
        "my-status/",
        MyQueueStatusView.as_view(),
        name="my-queue-status"
    ),

    path(
        "doctor/",
        DoctorQueueView.as_view(),
        name="doctor-queue"
    ),

    path(
        "call-next/",
        CallNextPatientView.as_view(),
        name="call-next-patient"
    ),

    path(
        "<int:pk>/complete/",
        CompleteConsultationView.as_view(),
        name="complete-consultation"
    ),
    path("receptionist/", ReceptionistQueueView.as_view(), name="receptionist-queue"),
    path("<int:pk>/priority/", UpdateQueuePriorityView.as_view(), name="update-queue-priority"),
    path("<int:pk>/ai-triage/", AITriageView.as_view(), name="ai-triage"),
]