import requests
from twilio.rest import Client
import os
import logging
from dotenv import load_dotenv

load_dotenv()

# ADD YOUR TWILIO CREDENTIALS IN .env FILE
TWILIO_SID = os.getenv('TWILIO_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
YOUR_PHONE_NUMBER = os.getenv('YOUR_PHONE_NUMBER')
STATIC_STREAM_URL = os.getenv('STATIC_STREAM_URL')

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def send_sms_alert():
    if not all([TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER, YOUR_PHONE_NUMBER, STATIC_STREAM_URL]):
        logging.error("Twilio or Stream configuration missing. Check your .env file!")
        return
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
    
    video_link = STATIC_STREAM_URL

    message_body = f"""STANDALONE ALERT TEST!
                   Live Stream: {video_link}
                   This is a manual test of the static stream alert system."""

    try:
        message = client.messages.create(
            body=message_body,
            from_=TWILIO_PHONE_NUMBER,
            to=YOUR_PHONE_NUMBER
        )
        logging.info(f"SMS Alert Sent Successfully... SID: {message.sid}")
    except Exception as e:
        logging.error(f"SMS Test Failed: {e}")

if __name__ == "__main__":
    send_sms_alert()