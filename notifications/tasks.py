from datetime import datetime, timedelta

from celery import shared_task
from django.utils import timezone

from appointments.models import Appointment
from .models import Notification
from .services import create_notification
from .messaging_service import send_sms, send_whatsapp


@shared_task
def send_appointment_reminders():

    now = timezone.localtime()
    reminder_limit = now + timedelta(minutes=30)

    appointments = Appointment.objects.filter(
        appointment_date=reminder_limit.date(),
        status=Appointment.Status.SCHEDULED
    )

    created_count = 0

    for appointment in appointments:

        appointment_datetime = timezone.make_aware(
            datetime.combine(
                appointment.appointment_date,
                appointment.appointment_time
            )
        )

        time_difference = appointment_datetime - now

        if timedelta(minutes=25) <= time_difference <= timedelta(minutes=30):

            already_sent = Notification.objects.filter(
                user=appointment.patient,
                notification_type=Notification.Type.REMINDER,
                title="Appointment Reminder",
                message__contains=f"appointment #{appointment.id}"
            ).exists()

            if not already_sent:

                create_notification(
                    user=appointment.patient,
                    notification_type=Notification.Type.REMINDER,
                    title="Appointment Reminder",
                    message=(
                        f"Reminder for appointment #{appointment.id}: "
                        f"Your appointment with "
                        f"{appointment.doctor.username} is in approximately "
                        f"30 minutes."
                    )
                )
                if appointment.patient.phone_number:
                    send_patient_message.delay(
                        appointment.patient.phone_number,
                        (
                            f"Reminder: Your appointment with "
                            f"{appointment.doctor.username} is in "
                            f"approximately 30 minutes."
                        )
                    )
                created_count += 1

    return f"{created_count} reminders created."

@shared_task(
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 3}
)
def send_patient_message(phone_number, message):
    results = {}

    try:
        sms = send_sms(phone_number, message)
        results["sms"] = sms.sid
    except Exception as error:
        results["sms_error"] = str(error)

    try:
        whatsapp = send_whatsapp(phone_number, message)
        results["whatsapp"] = whatsapp.sid
    except Exception as error:
        results["whatsapp_error"] = str(error)

    return results