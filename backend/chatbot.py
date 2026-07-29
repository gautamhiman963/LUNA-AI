from backend.emotion import detect_emotion
from backend.memory import add_memory, get_recent_memory
from backend.ai import generate_reply
from backend.personality import get_personality_prompt
from backend.profile_ai import extract_profile_ai
from backend.relationship import (
    get_relationship,
    update_relationship,
)
from backend.prompts import build_prompt
from backend.xp import add_xp

def build_history():
    """
    Build conversation history text for the AI prompt.
    """

    history = get_recent_memory()

    return "\n".join(
        f"User: {chat['user']}\nLuna: {chat['bot']}"
        for chat in history
    )


def chat_with_gfgpt(message, mode, language):
    """
    Generate a response using Luna AI.
    This function:
    1. Detects emotion
    2. Loads personality
    3. Loads relationship
    4. Loads conversation history
    5. Extracts user profile
    6. Builds AI prompt
    7. Generates response
    8. Updates memory
    9. Updates relationship
    """

    # -----------------------------
    # Emotion Detection
    # -----------------------------
    emotion, emoji, score = detect_emotion(message)

    # -----------------------------
    # Load Personality
    # -----------------------------
    personality = get_personality_prompt(mode)

    # -----------------------------
    # Load Relationship
    # -----------------------------
    relationship = get_relationship()

    # -----------------------------
    # Load Conversation History
    # -----------------------------
    history_text = build_history()

    # -----------------------------
    # Extract User Profile
    # -----------------------------
    profile = extract_profile_ai(message)

    # -----------------------------
    # Build Prompt
    # -----------------------------
    prompt = build_prompt(
        personality=personality,
        relationship=relationship,
        history_text=history_text,
        emotion=emotion,
        message=message,
        language=language,
        profile=profile,
    )

    # -----------------------------
    # Generate AI Response
    # -----------------------------
    answer = generate_reply(prompt)

    if not answer:
        return (
            emotion,
            emoji,
            "Sorry, I'm unable to respond right now."
        )

    # -----------------------------
    # Save Conversation
    # -----------------------------
    add_memory(
        message,
        answer,
        emotion
    )

    # -----------------------------
    # Update Relationship
    # -----------------------------
    update_relationship(
        message,
        answer
    )
    
    # -----------------------------
    # Update Experience Points
    # -----------------------------
    add_xp(10)

    return (
        emotion,
        emoji,
        answer
    )