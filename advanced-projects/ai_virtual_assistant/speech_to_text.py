import sounddevice as sd
import numpy as np
import speech_recognition as sr


def speech_to_text(duration=5, sample_rate=16000):
    recognizer = sr.Recognizer()
    try:
        # Record audio from the default microphone
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio_data = sr.AudioData(recording.tobytes(), sample_rate, 2)
        voice_data = recognizer.recognize_google(audio_data)
        return voice_data.strip()

    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return "REQUEST_ERROR"
    except Exception:
        return ""