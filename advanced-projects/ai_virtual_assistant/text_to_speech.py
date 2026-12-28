import threading
import pyttsx3

tts_lock = threading.Lock()


def text_to_speech(text):
    with tts_lock:
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)
        engine.say(text)
        engine.runAndWait()