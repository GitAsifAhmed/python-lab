# AI Desktop Virtual Assistant / Jarvis

A modular, non-blocking desktop voice assistant built with Python and Tkinter. It supports both voice and text commands, fetches live weather for any city via the Open-Meteo API, performs web searches, and speaks responses aloud using background threading so the UI never freezes.

## Features

* **Voice & Text Input:** Talk via your microphone or type commands (press `Enter` or click **Send**).
* **Non-Blocking UI:** Runs speech recognition, command execution, and text-to-speech in background threads with a live status indicator (`Ready`, `Listening...`, `Thinking...`, `Speaking...`).
* **Live Weather (No API Key Required):** Uses Open-Meteo's geocoding and forecast APIs to fetch temperature, humidity, wind speed, and conditions for any city (defaults to Dhaka).
* **Web Automation:** Opens YouTube, Google, or Spotify, and runs direct Google/YouTube searches.
* **Chat Log & Controls:** Includes timestamped conversation history, auto-scrolling, a **Clear** button, and a **Voice Output** mute toggle.
* **No PyAudio Required:** Uses `sounddevice` + `numpy` for microphone capture, avoiding C++/PortAudio build errors on newer Python versions (including Python 3.14 on Windows).

## Project Structure

```text
ai_virtual_assistant/
├── gui.py               # Tkinter desktop UI, threading, and chat log
├── action.py            # Command routing, search parsing, and responses
├── speech_to_text.py    # Microphone recording (sounddevice) + Google STT
├── text_to_speech.py    # Thread-safe voice output using pyttsx3
├── weather.py           # Open-Meteo geocoding & live weather lookup
└── image/
    └── jarvis.jpg       # Assistant avatar 