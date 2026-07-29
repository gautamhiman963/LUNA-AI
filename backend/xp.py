import json
import os

FILE = "memory/xp.json"

DEFAULT_DATA = {
    "xp": 0,
    "level": 1
}


def load_xp():
    if not os.path.exists(FILE):
        save_xp(DEFAULT_DATA)
        return DEFAULT_DATA.copy()

    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, dict):
            raise ValueError()

    except Exception:
        data = DEFAULT_DATA.copy()
        save_xp(data)

    return data


def save_xp(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def add_xp(amount):

    data = load_xp()

    data["xp"] += amount

    while data["xp"] >= data["level"] * 100:
        data["xp"] -= data["level"] * 100
        data["level"] += 1

    save_xp(data)

    return data


def get_xp():
    return load_xp()