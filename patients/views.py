from rest_framework import generics
from .models import PatientProfile
from .serializers import PatientProfileSerializer
from accounts.permissions import IsPatient


class PatientProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = PatientProfileSerializer
    permission_classes = [IsPatient]

    def get_object(self):
        return PatientProfile.objects.get(user=self.request.user)