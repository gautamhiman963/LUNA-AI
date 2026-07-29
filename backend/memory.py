import json
import os
from datetime import datetime

MEMORY_FILE = "memory/memory.json"

MAX_MEMORY = 100


def load_memory():
    """
    Load all stored conversations.
    """

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_memory(memory):
    """
    Save conversations to disk.
    """

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            memory,
            file,
            indent=4,
            ensure_ascii=False,
        )


def add_memory(user_message, bot_message, emotion):
    """
    Save one conversation.
    """

    memory = load_memory()

    memory.append(
        {
            "user": user_message.strip(),
            "bot": bot_message.strip(),
            "emotion": emotion,
            "timestamp": datetime.now().isoformat()
        }
    )

    # Keep only the latest conversations
    memory = memory[-MAX_MEMORY:]

    save_memory(memory)


def get_recent_memory(limit=10):
    """
    Return the latest conversations.
    """

    memory = load_memory()

    return memory[-limit:]


def clear_memory():
    """
    Delete all conversation history.
    """

    save_memory([])