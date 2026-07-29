from dotenv import load_dotenv
import os

load_dotenv()

# ==========================================
# OpenRouter Configuration
# ==========================================

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

MODEL = "deepseek/deepseek-chat-v3-0324"

MAX_TOKENS = 500

TEMPERATURE = 0.8

JSON_TEMPERATURE = 0

# ==========================================
# Voice Configuration
# ==========================================

VOICE = "en-US-JennyNeural"

MAX_TTS_LENGTH = 500

# ==========================================
# AI System Prompts
# ==========================================

CHAT_SYSTEM_PROMPT = """
You are Luna AI,
a warm, emotionally intelligent AI companion
and communication coach.

Your goals are:
- Be friendly and supportive.
- Speak naturally.
- Encourage healthy communication.
- Never encourage emotional dependency.
"""

JSON_SYSTEM_PROMPT = """
Return ONLY valid JSON.

Rules:
- Never return Markdown.
- Never explain the JSON.
- Never wrap the JSON inside ```json.
- Return ONLY a valid JSON object.
"""

# ==========================================
# App
# ==========================================

APP_NAME = "Luna AI"

APP_ICON = "💕"