import threading
import cv2
import mediapipe as mp
import speech_recognition as sr
from twilio.rest import Client
import geocoder
import requests
import time
import os
import logging
from dotenv import load_dotenv

load_dotenv()

# --- Twilio credentials and configuration loaded from .env ---
TWILIO_SID = os.getenv('TWILIO_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
YOUR_PHONE_NUMBER = os.getenv('YOUR_PHONE_NUMBER') # EMERGENCY PHONE NUMBER
FALL_THRESHOLD = int(os.getenv('FALL_THRESHOLD', 50)) #SET THRESHHOLD FOR FALL DETECTION ACCORDING TO YOUR NEED (DEFAULT: 50)

logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(threadName)s - %(message)s',
    handlers=[
        logging.FileHandler("emergency_system.log"),
        logging.StreamHandler() 
    ]
)

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

alert_sent = False

# Get dynamic Ngrok URL 
def get_ngrok_url():
    try:
        response = requests.get("http://127.0.0.1:4040/api/tunnels")
        response.raise_for_status() 
        tunnels = response.json().get("tunnels", [])
        for tunnel in tunnels:
            if tunnel["proto"] == "https":
                return tunnel["public_url"]
        logging.warning("Ngrok tunnel found, but no HTTPS tunnel available.")
        return "Ngrok URL unavailable (Check Ngrok status)"
    except requests.exceptions.RequestException as e:
        logging.error(f"Could not get Ngrok URL: {e}. Is Ngrok running?")
        return "Ngrok URL unavailable"

# Get Location
def get_location():
    g = geocoder.ip('me')
    if g.ok and g.latlng:
        lat, lon = g.latlng
        return f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
    logging.warning("Could not get IP-based location.")
    return "Location Unavailable"

# ALERT FUNCTION
def send_alert():
    global alert_sent
    if alert_sent:
        logging.info("Alert already sent. Skipping.")
        return
    
    alert_sent = True
    logging.critical("ALERT TRIGGERED! Sending SMS and placing call...")
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
    video_link = get_ngrok_url() 
    location_link = get_location()

    message_body = f""" EMERGENCY DETECTED!
                   Location: {location_link}
                   Live Stream: {video_link}
                   Please respond immediately."""
    
    try:
        message = client.messages.create(
            body=message_body,
            from_=TWILIO_PHONE_NUMBER,
            to=YOUR_PHONE_NUMBER
        )
        logging.critical(f"SMS Alert Sent! SID: {message.sid}")
    except Exception as e:
        logging.error(f"SMS Failed: {e}")
    try:
        call = client.calls.create(
            twiml='<Response><Say>Emergency detected! Check your live stream link immediately.</Say></Response>',
            to=YOUR_PHONE_NUMBER,
            from_=TWILIO_PHONE_NUMBER
        )
        logging.critical(f"Call Placed! SID: {call.sid}")
    except Exception as e:
        logging.error(f"Call Failed: {e}")

def start_camera_detection():
    global alert_sent
    logging.info("Camera detection thread started.")
    cap = cv2.VideoCapture(1)
    prev_hip_y = None
    if not cap.isOpened():
        logging.error("Failed to open camera 0.")
        return
    while cap.isOpened() and not alert_sent:
        success, frame = cap.read()
        if not success:
            logging.error("Failed to read camera frame.")
            break
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = pose.process(rgb_frame)
        if result.pose_landmarks:
            mp_drawing.draw_landmarks(
                frame, result.pose_landmarks, mp_pose.POSE_CONNECTIONS)
            hip_landmark = result.pose_landmarks.landmark[24]
            hip_y = hip_landmark.y * frame.shape[0]  
            if prev_hip_y:
                movement = abs(hip_y - prev_hip_y)    
                if movement > FALL_THRESHOLD:
                    logging.warning(f"Fall Detected! Movement: {movement:.2f} (Threshold: {FALL_THRESHOLD})")
                    send_alert()
                    break
            prev_hip_y = hip_y
        cv2.imshow("Camera Detection", frame)
        if cv2.waitKey(10) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
    logging.info("Camera detection thread stopped.")

def start_voice_detection():
    global alert_sent
    logging.info("Voice detection thread started.")
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    while not alert_sent:
        with mic as source:
            recognizer.adjust_for_ambient_noise(source)
            logging.info("Listening for 'help'...")
            try:
                audio = recognizer.listen(source, timeout=8, phrase_time_limit=5)
                text = recognizer.recognize_google(audio)
                logging.debug(f"Heard: {text}")
                if "help" in text.lower():
                    logging.warning("Voice Emergency Detected!")
                    send_alert()
                    break
            except sr.UnknownValueError:
                logging.info("Didn't understand audio.")
            except sr.WaitTimeoutError:
                logging.debug("Voice input timeout.")
            except Exception as e:
                logging.error(f"Voice recognition error: {e}")

    logging.info("Voice detection thread stopped.")

if __name__ == "__main__":
    logging.info("Emergency system initialized.")

    camera_thread = threading.Thread(target=start_camera_detection, name="CameraThread")
    voice_thread = threading.Thread(target=start_voice_detection, name="VoiceThread")
    
    camera_thread.start()
    voice_thread.start()
    
    camera_thread.join()
    voice_thread.join()
    
    logging.critical("System shutdown complete.")