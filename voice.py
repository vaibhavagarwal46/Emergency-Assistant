import speech_recognition as sr

def detect_voice_command():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print("Say something like 'help'...")

    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        audio = recognizer.listen(source, timeout=5)

    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")

        if "help" in text.lower():
            print("EMERGENCY DETECTED!")
        else:
            print("No emergency keyword detected.")
    except sr.UnknownValueError:
        print("Could not understand what you said.")
    except sr.RequestError:
        print("Could not connect to speech recognition service.")
    except sr.WaitTimeoutError:
        print("No speech detected in time.")
detect_voice_command()
