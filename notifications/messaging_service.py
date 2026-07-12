from decouple import config
from twilio.rest import Client


def get_twilio_client():
    return Client(
        config("TWILIO_ACCOUNT_SID"),
        config("TWILIO_AUTH_TOKEN")
    )


def send_sms(phone_number, message):
    client = get_twilio_client()

    return client.messages.create(
        body=message,
        from_=config("TWILIO_SMS_NUMBER"),
        to=phone_number
    )


def send_whatsapp(phone_number, message):
    client = get_twilio_client()

    return client.messages.create(
        body=message,
        from_=f"whatsapp:{config('TWILIO_WHATSAPP_NUMBER')}",
        to=f"whatsapp:{phone_number}"
    )