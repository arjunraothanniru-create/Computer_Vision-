import json
from datetime import datetime

def save_history(image_name, plate_number):

    record = {
        "image_name": image_name,
        "plate_number": plate_number,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    with open("data/history.json", "r") as f:
        history = json.load(f)

    history.append(record)

    with open("data/history.json", "w") as f:
        json.dump(history, f, indent=4)