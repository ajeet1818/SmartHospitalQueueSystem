from django.urls import path
from .views import HospitalDashboardView


urlpatterns = [
    path(
        "dashboard/",
        HospitalDashboardView.as_view(),
        name="hospital-dashboard"
    ),
]