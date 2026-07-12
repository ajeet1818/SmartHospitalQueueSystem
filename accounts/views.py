from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import User
from .serializers import RegisterSerializer, UserSerializer
from .permissions import IsDoctor

from notifications.tasks import send_patient_message


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        user = serializer.save()

        if user.phone_number:
            send_patient_message.delay(
                user.phone_number,
                (
                    f"Welcome {user.username}! "
                    f"Your Smart Hospital account has been "
                    f"registered successfully."
                )
            )


class ProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class DoctorOnlyView(APIView):
    permission_classes = [IsDoctor]

    def get(self, request):
        return Response({
            "message": "Welcome Doctor! You have doctor access."
        })