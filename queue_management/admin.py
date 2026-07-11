from django.contrib import admin
from .models import QueueEntry


@admin.register(QueueEntry)
class QueueEntryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "token_number",
        "appointment",
        "priority",
        "status",
        "checked_in_at",
    )

    list_filter = (
        "priority",
        "status",
    )

    search_fields = (
        "appointment__patient__username",
        "appointment__doctor__username",
    )