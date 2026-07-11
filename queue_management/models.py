from django.db import models
from appointments.models import Appointment


class QueueEntry(models.Model):

    class Priority(models.IntegerChoices):
        EMERGENCY = 1, "Emergency"
        URGENT = 2, "Urgent"
        NORMAL = 3, "Normal"

    class Status(models.TextChoices):
        WAITING = "WAITING", "Waiting"
        CALLED = "CALLED", "Called"
        IN_CONSULTATION = "IN_CONSULTATION", "In Consultation"
        COMPLETED = "COMPLETED", "Completed"
        SKIPPED = "SKIPPED", "Skipped"

    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE,
        related_name="queue_entry"
    )

    token_number = models.PositiveIntegerField()

    priority = models.PositiveSmallIntegerField(
        choices=Priority.choices,
        default=Priority.NORMAL
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.WAITING
    )

    checked_in_at = models.DateTimeField(auto_now_add=True)
    called_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = [
            "priority",
            "checked_in_at",
        ]

      #  constraints = [
         #   models.UniqueConstraint(
          #      fields=["appointment", "token_number"],
           #     name="unique_appointment_token"
         #   )
      #  ]

    def __str__(self):
        return f"Token {self.token_number} - {self.appointment.patient.username}"