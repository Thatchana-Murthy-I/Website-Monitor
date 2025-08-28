import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from pytz import timezone
from dotenv import  load_dotenv

load_dotenv()

fmt = "%Y-%m-%d %H:%M:%S"
utc_now = datetime.now(timezone('UTC'))
ist_now = utc_now.astimezone(timezone('Asia/Kolkata'))

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
TO_EMAIL = [to_mail.strip() for to_mail in os.getenv("TO_EMAIL", "").split(",") if to_mail.strip( )]

# def send_email_alert(working_websites, down_websites):
#     subject = f"Website Status Update"
#     body = f"Website Status Report ({ist_now.strftime(fmt)})\n\n"
#
#     if working_websites:
#         body += " Working Websites:\n\n"
#         body += "\n".join(f"- {name}: {url}" for name, url in working_websites) + "\n\n"
#     else:
#         body += "Working Websites: None\n\n"
#
#     if down_websites:
#         body += "Non-Working Websites:\n\n"
#         body += "\n".join(f"- {name}: {url}" for name, url in down_websites)
#     else:
#         body += "❌ Non-Working Websites: None"
#
#     msg = MIMEMultipart()
#     msg["From"] = EMAIL_ADDRESS
#     msg["To"] = ", ".join(TO_EMAIL)
#     msg["Subject"] = subject
#     msg.attach(MIMEText(body, "plain"))
#
#     try:
#         server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
#         server.starttls()
#         server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
#         server.sendmail(EMAIL_ADDRESS, TO_EMAIL, msg.as_string())
#         server.quit()
#         # print(f"[EMAIL SENT] Alert sent for {url} to {', '.join(TO_EMAIL)}")
#     except Exception as e:
#         print(f"[EMAIL FAILED] Could not send alert: {e}")

def send_email_alert(msg):
    subject = f"Website Status Update"
    body = msg


    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = ", ".join(TO_EMAIL)
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, TO_EMAIL, msg.as_string())
        server.quit()
        # print(f"[EMAIL SENT] Alert sent for {url} to {', '.join(TO_EMAIL)}")
    except Exception as e:
        print(f"[EMAIL FAILED] Could not send alert: {e}")


