import json
from backend.ai import generate_json


def analyze_message(message):

    prompt = f"""
You are an expert communication coach.

Analyze this message.

Message:

{message}

Return ONLY valid JSON.

Format:

{{
    "overall":88,
    "confidence":80,
    "friendliness":95,
    "respect":100,
    "clarity":85,
    "empathy":90,

    "strengths":[
        "...",
        "...",
        "..."
    ],

    "improvements":[
        "...",
        "...",
        "..."
    ],

    "better_message":"..."
}}
"""

    try:

        response = generate_json(prompt)
        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        return json.loads(response)

    except Exception as e:

        return {
            "overall": 0,
            "confidence": 0,
            "friendliness": 0,
            "respect": 0,
            "clarity": 0,
            "empathy": 0,
            "strengths": [],
            "improvements": [],
            "better_message": "Unable to analyze."
        }