from django.utils import timezone
from rest_framework import serializers

from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):

    patient_username = serializers.CharField(
        source="patient.username",
        read_only=True
    )

    doctor_username = serializers.CharField(
        source="doctor.username",
        read_only=True
    )

    class Meta:
        model = Appointment

        fields = (
            "id",
            "patient",
            "patient_username",
            "doctor",
            "doctor_username",
            "appointment_date",
            "appointment_time",
            "reason",
            "status",
            "created_at",
        )

        read_only_fields = (
            "patient",
            "status",
            "created_at",
        )

    def validate_doctor(self, doctor):
        if doctor.role != "DOCTOR":
            raise serializers.ValidationError(
                "Selected user is not a doctor."
            )

        if hasattr(doctor, "doctor_profile"):
            if not doctor.doctor_profile.is_available:
                raise serializers.ValidationError(
                    "Doctor is currently unavailable."
                )

        return doctor

    def validate(self, data):
        appointment_date = data.get("appointment_date")
        appointment_time = data.get("appointment_time")
        doctor = data.get("doctor")

        now = timezone.localtime()
        today = now.date()

        if appointment_date < today:
            raise serializers.ValidationError(
                "Past date appointments are not allowed."
            )

        if (
            appointment_date == today
            and appointment_time <= now.time()
        ):
            raise serializers.ValidationError(
                "Past time appointments are not allowed."
            )

        duplicate_slot = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time
        ).exclude(
            status=Appointment.Status.CANCELLED
        )

        if duplicate_slot.exists():
            raise serializers.ValidationError(
                "This doctor is already booked for this time slot."
            )

        return data