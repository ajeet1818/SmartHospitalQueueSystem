from rest_framework import generics

from .models import Appointment
from .serializers import AppointmentSerializer
from accounts.permissions import IsPatient, IsDoctor
from notifications.models import Notification
from notifications.services import create_notification
from notifications.tasks import send_patient_message


class BookAppointmentView(generics.CreateAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsPatient]

    def perform_create(self, serializer):
        appointment = serializer.save(
            patient=self.request.user
        )

        create_notification(
            user=self.request.user,
            notification_type=Notification.Type.APPOINTMENT,
            title="Appointment Booked",
            message=(
                f"Your appointment with "
                f"{appointment.doctor.username} is scheduled for "
                f"{appointment.appointment_date} at "
                f"{appointment.appointment_time}."
            )
        )
        if appointment.patient.phone_number:
            message = (
                f"Appointment booked successfully. "
                f"Doctor: {appointment.doctor.username}, "
                f"Date: {appointment.appointment_date}, "
                f"Time: {appointment.appointment_time}."
            )

            send_patient_message.delay(
                appointment.patient.phone_number,
                message
            )

class MyAppointmentsView(generics.ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsPatient]

    def get_queryset(self):
        return Appointment.objects.filter(
            patient=self.request.user
        ).order_by(
            "-appointment_date",
            "-appointment_time"
        )


class DoctorAppointmentsView(generics.ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsDoctor]

    def get_queryset(self):
        return Appointment.objects.filter(
            doctor=self.request.user
        ).order_by(
            "appointment_date",
            "appointment_time"
        )