import json
import os

DATA_FILE = "data/smoking_data.json"


def initialize_storage():
    """Create the JSON file if it doesn't exist."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as file:
            json.dump({"history": []}, file, indent=4)


def load_data():
    """Load smoking history."""
    initialize_storage()

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_data(data):
    """Save smoking history."""
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)