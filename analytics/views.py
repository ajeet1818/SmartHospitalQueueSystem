from django.db.models import Avg
from django.utils import timezone
from django.core.cache import cache

from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.permissions import IsAdmin
from appointments.models import Appointment
from queue_management.models import QueueEntry
from django.db import models

class HospitalDashboardView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        cache_key = "hospital_dashboard"

        cached_data = cache.get(cache_key)

        if cached_data is not None:
            return Response(cached_data)
        today = timezone.localdate()

        total_appointments = Appointment.objects.count()

        today_appointments = Appointment.objects.filter(
            appointment_date=today
        ).count()

        completed_appointments = Appointment.objects.filter(
            status=Appointment.Status.COMPLETED
        ).count()

        waiting_patients = QueueEntry.objects.filter(
            status=QueueEntry.Status.WAITING
        ).count()

        emergency_patients = QueueEntry.objects.filter(
            priority=QueueEntry.Priority.EMERGENCY,
            status=QueueEntry.Status.WAITING
        ).count()

        average_waiting_time = QueueEntry.objects.filter(
            called_at__isnull=False
        ).annotate(
            waiting_time=models.F("called_at") -
                         models.F("checked_in_at")
        ).aggregate(
            average=Avg("waiting_time")
        )["average"]

        data = {
            "total_appointments": total_appointments,
            "today_appointments": today_appointments,
            "completed_appointments": completed_appointments,
            "waiting_patients": waiting_patients,
            "emergency_patients": emergency_patients,
            "average_waiting_time": average_waiting_time,
        }

        cache.set(cache_key, data, timeout=60)

        return Response(data)