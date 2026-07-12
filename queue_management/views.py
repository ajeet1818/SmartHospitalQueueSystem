from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import Max
from django.utils import timezone
from django.core.cache import cache
from rest_framework import status
from .ai_service import analyze_symptoms
from .utils import broadcast_queue_update
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView
from notifications.tasks import send_patient_message
from appointments.models import Appointment
from accounts.permissions import (
    IsDoctor,
    IsPatient,
    IsReceptionist,
)

from .models import QueueEntry
from .serializers import QueueEntrySerializer
from notifications.models import Notification
from notifications.services import create_notification

User = get_user_model()


class CheckInView(generics.CreateAPIView):
    serializer_class = QueueEntrySerializer
    permission_classes = [IsPatient]

    @transaction.atomic
    def perform_create(self, serializer):
        appointment = serializer.validated_data["appointment"]

        if appointment.patient != self.request.user:
            raise ValidationError(
                "You can only check in for your own appointment."
            )

        if appointment.status == Appointment.Status.CANCELLED:
            raise ValidationError(
                "Cancelled appointment cannot be checked in."
            )

        if appointment.status == Appointment.Status.COMPLETED:
            raise ValidationError(
                "Completed appointment cannot be checked in."
            )

        if QueueEntry.objects.filter(
            appointment=appointment
        ).exists():
            raise ValidationError(
                "This appointment is already checked in."
            )

        User.objects.select_for_update().get(
            pk=appointment.doctor_id
        )

        max_token = QueueEntry.objects.filter(
            appointment__doctor=appointment.doctor,
            appointment__appointment_date=appointment.appointment_date
        ).aggregate(
            max_token=Max("token_number")
        )["max_token"]

        next_token = (max_token or 0) + 1

        serializer.save(
            token_number=next_token,
            priority=QueueEntry.Priority.NORMAL,
            status=QueueEntry.Status.WAITING
        )
        cache.delete(f"doctor_queue_{appointment.doctor_id}")
        appointment.status = Appointment.Status.WAITING
        appointment.save(update_fields=["status"])
        broadcast_queue_update(
                            appointment.doctor_id,
                            "PATIENT_CHECKED_IN"
                                    )

class MyQueueStatusView(generics.RetrieveAPIView):
    serializer_class = QueueEntrySerializer
    permission_classes = [IsPatient]

    def get_object(self):
        return generics.get_object_or_404(
            QueueEntry.objects.order_by("-checked_in_at"),
            appointment__patient=self.request.user,
            status__in=[
                QueueEntry.Status.WAITING,
                QueueEntry.Status.CALLED,
                QueueEntry.Status.IN_CONSULTATION,
            ]
        )


class DoctorQueueView(generics.ListAPIView):
    serializer_class = QueueEntrySerializer
    permission_classes = [IsDoctor]

    def get_queryset(self):
        cache_key = f"doctor_queue_{self.request.user.id}"

        cached_ids = cache.get(cache_key)

        if cached_ids is not None:
            return QueueEntry.objects.filter(
                id__in=cached_ids
            ).order_by("priority", "checked_in_at")

        queryset = QueueEntry.objects.filter(
            appointment__doctor=self.request.user,
            status=QueueEntry.Status.WAITING
        ).order_by("priority", "checked_in_at")

        queue_ids = list(
            queryset.values_list("id", flat=True)
        )

        cache.set(cache_key, queue_ids, timeout=60)

        return queryset

class CallNextPatientView(APIView):
    permission_classes = [IsDoctor]

    @transaction.atomic
    def post(self, request):
        queue_entry = (
            QueueEntry.objects
            .select_for_update()
            .filter(
                appointment__doctor=request.user,
                status=QueueEntry.Status.WAITING
            )
            .order_by(
                "priority",
                "checked_in_at"
            )
            .first()
        )

        if queue_entry is None:
            return Response({
                "message": "No patients are waiting."
            })

        queue_entry.status = QueueEntry.Status.CALLED
        queue_entry.called_at = timezone.now()

        queue_entry.save(
            update_fields=[
                "status",
                "called_at"
            ]
        )

        broadcast_queue_update(
            request.user.id,
            "PATIENT_CALLED"
        )

        cache.delete(
            f"doctor_queue_{request.user.id}"
        )

        patient = queue_entry.appointment.patient

        create_notification(
            user=patient,
            notification_type=Notification.Type.QUEUE,
            title="Your Turn is Next",
            message=(
                f"Token {queue_entry.token_number} has been called. "
                f"Please proceed to the doctor."
            )
        )

        if patient.phone_number:
            send_patient_message.delay(
                patient.phone_number,
                f"Token {queue_entry.token_number} has been called. "
                f"Please proceed to the doctor."
            )

        return Response(
            QueueEntrySerializer(queue_entry).data
        )


class CompleteConsultationView(APIView):
    permission_classes = [IsDoctor]

    @transaction.atomic
    def post(self, request, pk):
        queue_entry = generics.get_object_or_404(
            QueueEntry.objects.select_for_update(),
            pk=pk,
            appointment__doctor=request.user
        )

        queue_entry.status = QueueEntry.Status.COMPLETED
        queue_entry.completed_at = timezone.now()

        queue_entry.save(
            update_fields=[
                "status",
                "completed_at"
            ]
        )

        appointment = queue_entry.appointment
        appointment.status = Appointment.Status.COMPLETED
        appointment.save(
            update_fields=["status"]
        )

        cache.delete(
            f"doctor_queue_{appointment.doctor_id}"
        )

        broadcast_queue_update(
            appointment.doctor_id,
            "CONSULTATION_COMPLETED"
        )

        patient = appointment.patient

        create_notification(
            user=patient,
            notification_type=Notification.Type.QUEUE,
            title="Consultation Completed",
            message="Your consultation has been completed successfully."
        )

        if patient.phone_number:
            send_patient_message.delay(
                patient.phone_number,
                "Your consultation has been completed successfully."
            )

        return Response({
            "message": "Consultation completed successfully."
        })
    
class UpdateQueuePriorityView(APIView):
    permission_classes = [IsReceptionist]

    def patch(self, request, pk):
        queue_entry = generics.get_object_or_404(
            QueueEntry,
            pk=pk,
            status=QueueEntry.Status.WAITING
        )

        priority = request.data.get("priority")

        valid_priorities = [
            QueueEntry.Priority.EMERGENCY,
            QueueEntry.Priority.URGENT,
            QueueEntry.Priority.NORMAL,
        ]

        if priority not in valid_priorities:
            return Response(
                {
                    "error": "Priority must be 1, 2, or 3."
                },
                status=400
            )

        queue_entry.priority = priority
        queue_entry.save(update_fields=["priority"])
        broadcast_queue_update( queue_entry.appointment.doctor_id, "PRIORITY_UPDATED"  )
        cache.delete(f"doctor_queue_{queue_entry.appointment.doctor_id}")
        return Response(
            QueueEntrySerializer(queue_entry).data
        ) 
       
class ReceptionistQueueView(generics.ListAPIView):
    serializer_class = QueueEntrySerializer
    permission_classes = [IsReceptionist]

    def get_queryset(self):
        return QueueEntry.objects.filter(
            status=QueueEntry.Status.WAITING
        ).order_by(
            "priority",
            "checked_in_at"
        )    
    
class AITriageView(APIView):
    permission_classes = [IsReceptionist]

    def post(self, request, pk):

        queue_entry = generics.get_object_or_404(
            QueueEntry,
            pk=pk,
            status=QueueEntry.Status.WAITING
        )

        symptoms = request.data.get(
            "symptoms",
            ""
        ).strip()

        if len(symptoms) < 10:
            return Response(
                {
                    "error": (
                        "Please provide a meaningful "
                        "symptom description."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            result = analyze_symptoms(symptoms)

            return Response({
                "queue_entry_id": queue_entry.id,
                "patient": (
                    queue_entry
                    .appointment
                    .patient
                    .username
                ),
                "current_priority": (
                    queue_entry.get_priority_display()
                ),
                "ai_suggestion": result,
                "message": (
                    "AI suggestion generated. "
                    "Authorized staff must review "
                    "before changing queue priority."
                )
            })

        except Exception:
            return Response(
                {
                    "error": (
                        "AI triage service is temporarily "
                        "unavailable. Please perform "
                        "manual triage."
                    )
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )    