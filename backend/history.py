import json
import os
from datetime import datetime

FILE = "analytics/history.json"


def load_history():

    if not os.path.exists(FILE):
        return []

    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, list):
            return []

        return data

    except Exception:
        return []


def save_history(history):

    with open(FILE, "w", encoding="utf-8") as f:

        json.dump(
            history,
            f,
            indent=4,
            ensure_ascii=False,
        )


def add_analysis(analysis):

    history = load_history()

    history.append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            **analysis,
        }
    )

    # Keep only the latest 100 analyses
    history = history[-100:]

    save_history(history)


def get_history():

    return load_history()