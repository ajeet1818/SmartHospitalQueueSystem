from rest_framework.response import Response
from rest_framework.decorators import api_view


@api_view(["GET"])
def home(request):
    return Response({
        "project": "Smart Hospital Queue Management System",
        "status": "Backend API is running",
        "version": "1.0.0"
    })