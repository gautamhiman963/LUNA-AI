from backend.chatbot import chat_with_gfgpt
from backend.coach import (
    conversation_coach,
    review_message,
    practice_chat
)


def handle_chat(chat_mode, message, personality, language):

    if chat_mode == "💜 Companion":
        return chat_with_gfgpt(
            message,
            personality,
            language
        )

    elif chat_mode == "💬 Conversation Coach":

        response = conversation_coach(message)

        return (
            "neutral",
            "💬",
            response
        )

    elif chat_mode == "📝 Message Review":

        response = review_message(message)

        return (
            "neutral",
            "📝",
            response
        )

    elif chat_mode == "🎭 Practice Chat":

        response = practice_chat(
            "College Classmate",
            message
        )

        return (
            "neutral",
            "🎭",
            response
        )

    return (
        "neutral",
        "🤖",
        "Sorry, I couldn't understand the selected mode."
    )