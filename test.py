import os
from dotenv import load_dotenv
import requests
import schedule
import time
from datetime import datetime
from mail_handler import send_email_alert
# import 

load_dotenv()
#====================================| SMS Handler |===============================================================

FAST2SMS_API_KEY = os.getenv("FASTSMS_API_KEY")
FAST2SMS_URL = os.getenv("FAST2SMS_URL")
#====================================| SMS Handler |===============================================================

# def server_down_sms():
#     headers = {
#             'authorization': FAST2SMS_API_KEY,
#             'Content-Type': "application/x-www-form-urlencoded", }
#
#     payload = {
#                 "route": "dlt",
#                 "sender_id": "ELENAA",
#                 "message": "195390",
#                 "variables_values": "",
#                 "schedule_time": "",
#                 "flash": 0,
#                 "numbers": 9566722424,
#                 }
#     try:
#         response = requests.get(FAST2SMS_URL, data=payload, headers=headers)
#         return response.ok and response.json().get("return") is True
#     except requests.exceptions.RequestException as e:
#         print(f"Error sending user SMS: {str(e)}")
#         return False
#
#
# def server_restored_sms():
#     headers = {
#         'authorization': FAST2SMS_API_KEY,
#         'Content-Type': "application/x-www-form-urlencoded", }
#
#     payload = {
#         "route": "dlt",
#         "sender_id": "ELENAA",
#         "message": "195304",
#         "variables_values": "",
#         "schedule_time": "",
#         "flash": 0,
#         "numbers": 9566722424,
#     }
#     try:
#         response = requests.get(FAST2SMS_URL, data=payload, headers=headers)
#         return response.ok and response.json().get("return") is True
#     except requests.exceptions.RequestException as e:
#         print(f"Error sending user SMS: {str(e)}")
#         return False

#=====================================================================================================


# URLS = {
#     "L1": ["https://www.google.com", "https://www.github.com"],
#     "L2": ["https://www.w3schools.com/",],
#     "L3": ["http://192.168.42.27:8000/api/", ]
# }

# URLS = [
#         "https://staff.elenageo.in:3333/",  # L1
#         "https://mail.elenageo.in:2222/",  # L1
#         "https://gnssindia.com/login", #L2
#         "https://admin.76nda.com", #L2
#         "https://76nda.com", #L2
#         "https://elenageo.com", #L2
#         "https://elenageosystems.com", #L2
#         "https://elenahhn.com", #website - l2
#         "https://elenagc.com" #website - l2
#         "https://elenaivts.com:7443/ivts",#Windows
#     ]


URLS = [url.strip() for url in os.getenv("URLS", "").split(",") if url.strip( )]
website_status = {url: None for url in URLS}


def check_websites():
    time_now = datetime.now()
    print(URLS)
    print(f"\n[{time_now.strftime('%Y-%m-%d %H:%M:%S')}] Monitoring URLs:")
    for url in URLS:
        previous_status = website_status[url]
        try:
            response = requests.get(url, timeout=10)
            current_status = "UP" if response.status_code == 200 else "DOWN"

        except Exception as e:
            print(f"Exception in check_websites : {e}")
            current_status = "DOWN"
            website_status[url] = "DOWN"

        if previous_status != "DOWN" and current_status == "DOWN":
            website_status[url] = "DOWN"
            send_email_alert(f"Server DOWN: {url}")
            # server_down_sms()

        elif previous_status == "DOWN" and current_status == "UP":
            website_status[url] = "UP"
            send_email_alert(f"Server RESTORED: {url}")
            # server_restored_sms()

        elif previous_status == "DOWN" and current_status == "DOWN":
            website_status[url] = "DOWN"
            send_email_alert(f"Server DOWN for so long: {url}")
            # server_down_sms()

        else:
            website_status[url] = current_status
            print(website_status)


schedule.every(1).minutes.do(check_websites)
check_websites()

while True:
    schedule.run_pending()
    time.sleep(1)
