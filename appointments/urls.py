from django.urls import path
from .views import (
    BookAppointmentView,
    MyAppointmentsView,
    DoctorAppointmentsView,
)


urlpatterns = [
    path("book/", BookAppointmentView.as_view(), name="book-appointment"),
    path("my/", MyAppointmentsView.as_view(), name="my-appointments"),
    path("doctors/", DoctorAppointmentsView.as_view(), name="doctor-appointments"),
]
