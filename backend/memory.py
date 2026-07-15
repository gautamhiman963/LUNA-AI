import json
import os
from datetime import datetime

MEMORY_FILE = "memory/memory.json"


def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_memory(memory):

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)


def add_memory(user_message, bot_message, emotion):

    memory = load_memory()

    memory.append(
        {
            "user": user_message,
            "bot": bot_message,
            "emotion": emotion,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    )

    save_memory(memory)


def get_recent_memory(limit=10):

    memory = load_memory()

    return memory[-limit:]