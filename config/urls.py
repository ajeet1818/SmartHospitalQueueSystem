"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from .views import (
    home,
    login_page,
    register_page,
    patient_dashboard,
    doctor_dashboard,
    receptionist_dashboard,
    admin_dashboard,
)



urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("", home, name="home"),
    path("api/doctors/", include("doctors.urls")),
    path("api/patients/", include("patients.urls")),
    path("api/appointments/", include("appointments.urls")),
    path("api/queue/",include("queue_management.urls")),
    path("api/notifications/",include("notifications.urls")),
    path("api/analytics/",include("analytics.urls")),
    path("", home, name="home"),
    path("login/", login_page, name="login-page"),
    path("register/", register_page, name="register-page"),
    path("patient-dashboard/", patient_dashboard, name="patient-dashboard"),
    path("doctor-dashboard/", doctor_dashboard, name="doctor-dashboard"),
    path("receptionist-dashboard/", receptionist_dashboard, name="receptionist-dashboard"),
    path("hospital-admin-dashboard/", admin_dashboard, name="admin-dashboard"),
    ]