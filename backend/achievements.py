import json
import os

FILE = "memory/achievements.json"

DEFAULT_ACHIEVEMENTS = {
    "first_chat": False,
    "fifty_messages": False,
    "hundred_messages": False,
    "friend_level": False,
    "best_friend": False,
    "companion": False,
}


def load_achievements():

    if not os.path.exists(FILE):

        save_achievements(DEFAULT_ACHIEVEMENTS.copy())

        return DEFAULT_ACHIEVEMENTS.copy()

    try:

        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        # If file contains wrong type, reset it
        if not isinstance(data, dict):
            raise ValueError("Invalid achievements format")

    except Exception:

        data = DEFAULT_ACHIEVEMENTS.copy()
        save_achievements(data)

    for key, value in DEFAULT_ACHIEVEMENTS.items():
        data.setdefault(key, value)

    return data


def save_achievements(data):

    with open(FILE, "w", encoding="utf-8") as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False,
        )


def update_achievements(relationship):

    achievements = load_achievements()

    messages = relationship["messages"]
    level = relationship["level"]

    if messages >= 1:
        achievements["first_chat"] = True

    if messages >= 50:
        achievements["fifty_messages"] = True

    if messages >= 100:
        achievements["hundred_messages"] = True

    if level == "Friend":
        achievements["friend_level"] = True

    if level == "Best Friend":
        achievements["best_friend"] = True

    if level == "Companion":
        achievements["companion"] = True

    save_achievements(achievements)

    return achievements


def get_achievements():
    return load_achievements()