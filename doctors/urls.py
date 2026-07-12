from django.urls import path

from .views import DoctorProfileView, DoctorListView


urlpatterns = [
    path("profile/", DoctorProfileView.as_view(), name="doctor-profile"),
    path("", DoctorListView.as_view(), name="doctor-list"),
]