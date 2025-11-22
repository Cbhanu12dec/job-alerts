from datetime import datetime
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import List
from config import EMAIL_FROM, EMAIL_PASSWORD, EMAIL_TO

from scrapers.base import Job

def send_jobs_email(source_name: str, jobs: List[Job]) -> None:
    if not EMAIL_FROM or not EMAIL_PASSWORD or not EMAIL_TO:
        print("⚠️ Email config missing. Skipping email.")
        return

    subject = f"{source_name} - New Jobs ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = EMAIL_FROM
    msg["To"] = ", ".join(EMAIL_TO)

    html = [
        "<html><body>",
        f"<h2>📋 {source_name}</h2>",
        "<table border='1' cellpadding='5' cellspacing='0'>",
        "<tr><th>Job ID</th><th>Title</th><th>Location</th></tr>",
    ]

    for job in jobs:
        title_link = f"<a href='{job.url}' target='_blank'>{job.title}</a>"
        html.append(
            f"<tr><td>{job.job_id}</td><td>{title_link}</td><td>{job.location}</td></tr>"
        )

    html.append("</table></body></html>")
    msg.attach(MIMEText("".join(html), "html"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_FROM, EMAIL_PASSWORD)
            server.sendmail(EMAIL_FROM, EMAIL_TO, msg.as_string())
        print(f"✅ Email sent: {source_name} ({len(jobs)} jobs)")
    except Exception as e:
        print(f"❌ Email failed ({source_name}): {e}")
