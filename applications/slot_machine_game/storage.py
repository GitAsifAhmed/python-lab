import json
import os

SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save_data.json")

DEFAULT_DATA = {
    "balance": 0,
    "total_spins": 0,
    "total_wins": 0,
    "biggest_win": 0
}


def load_data():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r") as file:
                data = json.load(file)
                return data
        except (json.JSONDecodeError, IOError):
            pass
    return DEFAULT_DATA.copy()


def save_data(data):
    with open(SAVE_FILE, "w") as file:
        json.dump(data, file, indent=4)