from rest_framework import serializers
from .models import PatientProfile


class PatientProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = PatientProfile
        fields = (
            "id",
            "username",
            "date_of_birth",
            "gender",
            "blood_group",
            "emergency_contact",
            "address",
        )