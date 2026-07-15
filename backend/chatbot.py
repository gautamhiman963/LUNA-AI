from email import message
from dotenv import load_dotenv
from backend.emotion import detect_emotion
from backend.memory import add_memory
from backend.memory import get_recent_memory
from backend.ai import generate_reply
from backend.personality import get_personality_prompt
from backend.profile_ai import extract_profile_ai
from backend.relationship import (get_relationship,update_relationship)
from backend.prompts import build_prompt
from backend.profile_ai import extract_profile_ai
load_dotenv()

profile = extract_profile_ai(message)

def chat_with_gfgpt(message, mode, language):

    emotion, emoji, score = detect_emotion(message)

    personality = get_personality_prompt(mode)

    relationship = get_relationship()

    history = get_recent_memory()

    history_text = ""

    for chat in history:
        history_text += f"""
User: {chat['user']}
Luna: {chat['bot']}
"""

    # -------------------------------
    # Extract and load user profile
    # -------------------------------
    profile = extract_profile_ai(message)

    # -------------------------------
    # Build Prompt
    # -------------------------------
    prompt = build_prompt(
        personality,
        relationship,
        history_text,
        emotion,
        message,
        language,
        profile
    )

    answer = generate_reply(prompt)

    add_memory(message, answer, emotion)

    update_relationship(message, answer)

    return emotion, emoji, answer
    