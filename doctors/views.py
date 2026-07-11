from rest_framework import generics
from .models import DoctorProfile
from .serializers import DoctorProfileSerializer
from accounts.permissions import IsDoctor


class DoctorProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = DoctorProfileSerializer
    permission_classes = [IsDoctor]

    def get_object(self):
        return DoctorProfile.objects.get(user=self.request.user)