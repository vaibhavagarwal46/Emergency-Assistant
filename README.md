# AI-Powered Personal Emergency Assistant  
### Voice + Camera Based Real-Time Emergency Detection System

An intelligent emergency monitoring system that uses **Computer Vision** and **Voice Recognition** to detect distress situations such as:

- Fall / Collapse Detection  
- Voice Distress Detection (“Help”)  
- Abnormal movement / emergency scenarios  

When an emergency is detected, the system:

- Sends an SMS Alert  
- Places an Emergency Call  
- Shares Live Video Stream  
- Sends Approximate Location  

## Features

- Webcam-based Fall Detection (OpenCV)
- Voice Recognition (“Help” detection)
- Automatic Location Detection (IP-based)
- SMS Alerts via Twilio API
- Emergency Call via Twilio API
- GUI Interface (Tkinter)
- Live Camera Streaming (Flask)
- Multi-threaded Monitoring

## Tech Stack

- Python 3.x
- OpenCV
- MediaPipe
- SpeechRecognition
- PyAudio
- Flask
- Twilio API
- Geocoder
- Tkinter

# Setup & Installation

## (1) Clone Repository

- git clone https://github.com/vaibhavagarwal46/Emergency-Assistant.git
- cd emergency-assistant

## (2) Create Virtual Environment (Optional)

- python -m venv venv
- venv\Scripts\activate        # Windows

source venv/bin/activate     # Mac/Linux

## (3) Install Dependencies

pip install opencv-python mediapipe SpeechRecognition pyaudio twilio flask geocoder pillow


# Twilio Configuration

## (4) Create your account on Twilio and get credentials from twilio dashboard :

- Account SID
- Auth Token
- Twilio Phone Number

IF YOU CAN BUY THE PAID VERSION OF THIS THEN THAT WILL BENEFIT YOU 

## (5) Verify Phone Number on which you want to send SMS and Call

## (6) Create .env file in the project folder and add your credentials

- TWILIO_SID = "your_account_sid"
- TWILIO_AUTH_TOKEN = "your_auth_token"
- TWILIO_PHONE_NUMBER = "+xxxxxxxxxx"
- EMERGENCY_CONTACT = "+XXXXXXXXXXXX"

# How to Run the Project

## Start Stream Server

 run ** python stream_server.py **

## Run Main Application

Open another terminal:
 run ** python main.py **

# Troubleshooting ->

## If SMS Not Received

- Verify phone number in Twilio  
- Check Twilio Messaging Logs  
- Ensure correct country code (+91)

## If Webcam Not Opening

Try changing index:
cv2.VideoCapture(0)
cv2.VideoCapture(1)

# Future Improvements

- Fire / Smoke Detection  
- Scream Detection  
- ML-based Fall Classifier  
- Mobile App Integration  
- Cloud Deployment  

# Author

**Vaibhav Agarwal**  
B.Tech Computer Science  
Email: vaibhavwork478@gmail.com  
GitHub: https://github.com/vaibhavagarwal46 

