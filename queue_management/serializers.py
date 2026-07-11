from rest_framework import serializers

from .models import QueueEntry


class QueueEntrySerializer(serializers.ModelSerializer):

    patient_username = serializers.CharField(
        source="appointment.patient.username",
        read_only=True
    )

    doctor_username = serializers.CharField(
        source="appointment.doctor.username",
        read_only=True
    )

    appointment_date = serializers.DateField(
        source="appointment.appointment_date",
        read_only=True
    )

    class Meta:
        model = QueueEntry

        fields = (
            "id",
            "appointment",
            "patient_username",
            "doctor_username",
            "appointment_date",
            "token_number",
            "priority",
            "status",
            "checked_in_at",
            "called_at",
            "completed_at",
        )

        read_only_fields = (
            "token_number",
            "priority",
            "status",
            "checked_in_at",
            "called_at",
            "completed_at",
        )