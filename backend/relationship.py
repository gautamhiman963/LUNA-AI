import json
import os
from datetime import datetime
from backend.achievements import update_achievements
FILE = "memory/relationship.json"

DEFAULT_RELATIONSHIP = {
    "score": 0,
    "messages": 0,
    "level": "Stranger",
    "streak": 0,
    "last_chat": "",
}


LEVELS = [
    (20, "Stranger"),
    (40, "Friend"),
    (60, "Close Friend"),
    (80, "Best Friend"),
    (101, "Companion"),
]


def load_relationship():
    """
    Load relationship data.
    """

    if not os.path.exists(FILE):
        save_relationship(DEFAULT_RELATIONSHIP.copy())
        return DEFAULT_RELATIONSHIP.copy()

    try:

        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

    except (json.JSONDecodeError, FileNotFoundError):

        data = DEFAULT_RELATIONSHIP.copy()

    for key, value in DEFAULT_RELATIONSHIP.items():
        data.setdefault(key, value)

    return data


def save_relationship(data):
    """
    Save relationship data.
    """

    with open(FILE, "w", encoding="utf-8") as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False,
        )


def calculate_level(score):
    """
    Determine relationship level.
    """

    for limit, level in LEVELS:
        if score < limit:
            return level

    return "Companion"


def update_relationship(user_message, ai_response):
    """
    Update relationship after each conversation.
    """

    data = load_relationship()

    data["messages"] += 1

    data["score"] = min(
        data["score"] + 2,
        100
    )

    data["level"] = calculate_level(
        data["score"]
    )

    data["last_chat"] = datetime.now().isoformat()

    save_relationship(data)

    update_achievements(data)

    return data


def get_relationship():
    """
    Return relationship information.
    """

    return load_relationship()


def reset_relationship():
    """
    Reset relationship progress.
    """

    save_relationship(DEFAULT_RELATIONSHIP.copy())