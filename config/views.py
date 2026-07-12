from django.shortcuts import render


def home(request):
    return render(request, "index.html")


def login_page(request):
    return render(request, "login.html")


def register_page(request):
    return render(request, "register.html")


def patient_dashboard(request):
    return render(request, "patient-dashboard.html")


def doctor_dashboard(request):
    return render(request, "doctor-dashboard.html")


def receptionist_dashboard(request):
    return render(request, "receptionist-dashboard.html")


def admin_dashboard(request):
    return render(request, "admin-dashboard.html")