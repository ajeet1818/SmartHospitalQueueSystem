from rest_framework import generics
from .models import DoctorProfile
from .serializers import DoctorProfileSerializer
from accounts.permissions import IsDoctor
from rest_framework.permissions import IsAuthenticated

from accounts.models import User
from accounts.serializers import UserSerializer


class DoctorProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = DoctorProfileSerializer
    permission_classes = [IsDoctor]

    def get_object(self):
        return DoctorProfile.objects.get(user=self.request.user)

class DoctorListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return User.objects.filter(
            role="DOCTOR"
        ).order_by("username")    