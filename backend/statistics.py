import os
import json

MEMORY_FILE = "memory/memory.json"


def emotion_stats():

    if not os.path.exists(MEMORY_FILE):
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        memory = json.load(file)

    stats = {}

    for chat in memory:

        emotion = chat.get("emotion", "neutral")

        stats[emotion] = stats.get(emotion, 0) + 1

    return stats