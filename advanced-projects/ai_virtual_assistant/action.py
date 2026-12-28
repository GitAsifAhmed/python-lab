import datetime
import urllib.parse
import webbrowser
from weather import get_weather


def handle_action(data):
    user_data = data.lower().strip()

    if not user_data:
        return "I didn't catch that. Could you repeat?", False

    if "what is your name" in user_data or "who are you" in user_data:
        return "My name is Virtual Assistant.", False

    elif "hello" in user_data or "hi" in user_data:
        return "Hi! How can I help you today?", False

    elif "good morning" in user_data:
        return "Good morning! How can I assist you?", False

    elif "time" in user_data:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}.", False

    elif "date" in user_data:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today}.", False

    elif "weather" in user_data:
        city = "Dhaka"
        if " in " in user_data:
            city = user_data.split(" in ", 1)[1].strip("?.! ")
        return get_weather(city), False

    elif "search youtube for" in user_data:
        query = user_data.split("search youtube for", 1)[1].strip()
        url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
        webbrowser.open(url)
        return f"Searching YouTube for {query}.", False

    elif "search for" in user_data or "google" in user_data:
        if "search for" in user_data:
            query = user_data.split("search for", 1)[1].strip()
        else:
            query = user_data.replace("google", "", 1).strip()
        url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        webbrowser.open(url)
        return f"Searching Google for {query}.", False

    elif "open youtube" in user_data:
        webbrowser.open("https://www.youtube.com")
        return "YouTube is ready for you.", False

    elif "open google" in user_data:
        webbrowser.open("https://www.google.com")
        return "Google is ready for you.", False

    elif "play music" in user_data:
        webbrowser.open("https://open.spotify.com")
        return "Opening Spotify for you.", False

    elif "shutdown" in user_data or "exit" in user_data or "bye" in user_data:
        return "Goodbye! Shutting down.", True

    else:
        return "I'm not sure how to handle that yet. Try asking for the weather, time, or a web search.", False