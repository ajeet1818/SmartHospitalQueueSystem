from django.db.models import Q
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

    queue_position = serializers.SerializerMethodField()
    estimated_waiting_time = serializers.SerializerMethodField()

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
            "queue_position",
            "estimated_waiting_time",
            "checked_in_at",
            "called_at",
            "completed_at",
        )

        read_only_fields = (
            "token_number",
            "priority",
            "status",
            "queue_position",
            "estimated_waiting_time",
            "checked_in_at",
            "called_at",
            "completed_at",
        )

    def get_queue_position(self, obj):

        if obj.status != QueueEntry.Status.WAITING:
            return 0

        patients_ahead = QueueEntry.objects.filter(
            appointment__doctor=obj.appointment.doctor,
            appointment__appointment_date=obj.appointment.appointment_date,
            status=QueueEntry.Status.WAITING,
        ).filter(
            Q(priority__lt=obj.priority)
            |
            Q(
                priority=obj.priority,
                checked_in_at__lt=obj.checked_in_at
            )
            |
            Q(
                priority=obj.priority,
                checked_in_at=obj.checked_in_at,
                id__lt=obj.id
            )
        ).count()

        return patients_ahead + 1

    def get_estimated_waiting_time(self, obj):

        position = self.get_queue_position(obj)

        if position == 0:
            return 0

        try:
            consultation_duration = (
                obj.appointment.doctor
                .doctor_profile
                .consultation_duration
            )
        except AttributeError:
            consultation_duration = 15

        return (position - 1) * consultation_duration