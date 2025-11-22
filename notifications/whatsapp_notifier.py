from typing import List
from twilio.rest import Client
from config import TWILIO_SID, TWILIO_TOKEN, WHATSAPP_FROM, WHATSAPP_TO
from scrapers.base import Job

def send_jobs_whatsapp(source_name: str, jobs: List[Job]) -> None:
    if not (TWILIO_SID and TWILIO_TOKEN and WHATSAPP_FROM and WHATSAPP_TO):
        print("⚠️ WhatsApp config missing. Skipping WhatsApp.")
        return

    client = Client(TWILIO_SID, TWILIO_TOKEN)

    for job in jobs:
        body = (
            f"🆕 New {source_name} Job\n\n"
            f"🔹 {job.title}\n"
            f"📍 {job.location}\n"
            f"🆔 {job.job_id}\n"
            f"🔗 {job.url}\n\n"
            f"FAANG Job Bot 🤖"
        )

        try:
            client.messages.create(
                body=body,
                from_=WHATSAPP_FROM,
                to=WHATSAPP_TO,
            )
            print(f"📲 WhatsApp sent: {source_name} - {job.job_id}")
        except Exception as e:
            print(f"❌ WhatsApp failed for {job.job_id}: {e}")
