from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError


class DoctorProfile(models.Model):

    class Specialization(models.TextChoices):
        GENERAL = "GENERAL", "General Physician"
        CARDIOLOGY = "CARDIOLOGY", "Cardiology"
        ORTHOPEDICS = "ORTHOPEDICS", "Orthopedics"
        NEUROLOGY = "NEUROLOGY", "Neurology"
        DERMATOLOGY = "DERMATOLOGY", "Dermatology"
        PEDIATRICS = "PEDIATRICS", "Pediatrics"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="doctor_profile"
    )

    specialization = models.CharField(
        max_length=30,
        choices=Specialization.choices
    )

    license_number = models.CharField(
        max_length=50,
        unique=True
    )

    consultation_duration = models.PositiveIntegerField(
        default=15,
        help_text="Average consultation duration in minutes"
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def clean(self):
        if self.user.role != "DOCTOR":
            raise ValidationError(
            "Only users with DOCTOR role can have a DoctorProfile."
        )
    def __str__(self):
        return f"Dr. {self.user.get_full_name() or self.user.username}"