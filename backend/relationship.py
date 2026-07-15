import json
import os

FILE = "memory/relationship.json"


def load_relationship():
    if not os.path.exists(FILE):
        data = {
            "score": 0,
            "messages": 0,
            "level": "Stranger"
        }

        with open(FILE, "w") as f:
            json.dump(data, f, indent=4)

        return data

    with open(FILE, "r") as f:
        return json.load(f)


def save_relationship(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def update_relationship(user_message, ai_response):

    data = load_relationship()

    data["messages"] += 1

    # Increase score for every conversation
    data["score"] = min(data["score"] + 2, 100)

    score = data["score"]

    if score < 20:
        data["level"] = "Stranger"

    elif score < 40:
        data["level"] = "Friend"

    elif score < 60:
        data["level"] = "Close Friend"

    elif score < 80:
        data["level"] = "Best Friend"

    else:
        data["level"] = "Companion"

    save_relationship(data)

    return data


def get_relationship():
    return load_relationship()