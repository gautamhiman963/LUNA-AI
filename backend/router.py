from backend.chatbot import chat_with_gfgpt
from backend.coach import (
    conversation_coach,
    review_message,
    practice_chat,
)
from backend.chat_analyzer import analyze_chat


def companion_handler(message, personality, language):
    return chat_with_gfgpt(
        message,
        personality,
        language,
    )


def conversation_handler(message, personality, language):
    return (
        "neutral",
        "💬",
        conversation_coach(message),
    )


def review_handler(message, personality, language):
    return (
        "neutral",
        "📝",
        review_message(message),
    )


def practice_handler(message, personality, language):
    return (
        "neutral",
        "🎭",
        practice_chat(
            "College Classmate",
            message
        ),
    )


def analyzer_handler(message, personality, language):
    result = analyze_chat(message)

    response = f"""
# 📊 Chat Analysis

**Messages:** {result['messages']}

**Dominant Emotion:** {result['dominant_emotion']}

**Emotion Distribution:**

{result['emotion_count']}
"""

    return (
        "neutral",
        "📊",
        response,
    )


ROUTES = {
    "💜 Companion": companion_handler,
    "💬 Conversation Coach": conversation_handler,
    "📝 Message Review": review_handler,
    "🎭 Practice Chat": practice_handler,
    "📊 Chat Analyzer": analyzer_handler,
}


def handle_chat(chat_mode, message, personality, language):
    """
    Route the request to the selected AI mode.
    """

    handler = ROUTES.get(chat_mode)

    if handler is None:
        return (
            "neutral",
            "🤖",
            "Unknown chat mode selected.",
        )

    return handler(
        message,
        personality,
        language,
    )