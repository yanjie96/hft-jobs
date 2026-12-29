"""Format and send the new-role email alert.

Sending uses plain SMTP with credentials from environment variables, so no
secrets live in the repo:
    SMTP_HOST, SMTP_PORT (default 587), SMTP_USER, SMTP_PASSWORD
On the Muse VM the alert is sent through the connected Gmail account
instead; this module's format_email() is shared either way.
"""

import os
import smtplib
from email.message import EmailMessage

from .models import Job


def format_email(new_jobs: list[Job]) -> tuple[str, str]:
    """Return (subject, body) for an alert about new matching roles."""
    if len(new_jobs) == 1:
        job = new_jobs[0]
        subject = f"New Data Engineer role in NYC: {job.firm} — {job.title}"
    else:
        subject = f"{len(new_jobs)} new Data Engineer roles in NYC"
    lines = ["New Data Engineer role(s) in NYC:", ""]
    for job in new_jobs:
        lines.append(f"- {job.firm}: {job.title} ({job.location})")
        lines.append(f"  {job.url}")
    return subject, "\n".join(lines) + "\n"


def send_email(to: str, subject: str, body: str) -> None:
    msg = EmailMessage()
    msg["To"] = to
    msg["From"] = os.environ["SMTP_USER"]
    msg["Subject"] = subject
    msg.set_content(body)
    with smtplib.SMTP(os.environ["SMTP_HOST"], int(os.environ.get("SMTP_PORT", "587"))) as smtp:
        smtp.starttls()
        smtp.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
        smtp.send_message(msg)
