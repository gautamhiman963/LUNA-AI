import json

from backend.ai import generate_json
from backend.history import add_analysis

DEFAULT_ANALYSIS = {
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


def analyze_message(message):
    """
    Analyze the user's communication style.
    """

    prompt = f"""
You are an expert communication coach.

Analyze the following message.

Message:
{message}

Return ONLY valid JSON.

Use EXACTLY this schema.

{{
    "overall": 88,
    "confidence": 80,
    "friendliness": 95,
    "respect": 100,
    "clarity": 85,
    "empathy": 90,
    "strengths": [
        "strength 1",
        "strength 2",
        "strength 3"
    ],
    "improvements": [
        "improvement 1",
        "improvement 2",
        "improvement 3"
    ],
    "better_message": "Improved version of the message"
}}

Rules:

- Use these exact keys:
  overall
  confidence
  friendliness
  respect
  clarity
  empathy
  strengths
  improvements
  better_message

- Scores must be integers from 0 to 100.
- strengths must contain exactly 3 items.
- improvements must contain exactly 3 items.
- Return ONLY JSON.
- Do not use markdown.
- Do not add explanations.
"""

    try:

        response = generate_json(prompt)

        response = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        analysis = json.loads(response)
        analysis = {
    "overall": analysis.get("overall", analysis.get("Overall Score", 0)),
    "confidence": analysis.get("confidence", analysis.get("Confidence", 0)),
    "friendliness": analysis.get("friendliness", analysis.get("Friendliness", 0)),
    "respect": analysis.get("respect", analysis.get("Respect", 0)),
    "clarity": analysis.get("clarity", analysis.get("Clarity", 0)),
    "empathy": analysis.get("empathy", analysis.get("Empathy", 0)),
    "strengths": analysis.get("strengths", []),
    "improvements": analysis.get("improvements", []),
    "better_message": analysis.get("better_message", "")
}

        # Fill missing keys
        for key, value in DEFAULT_ANALYSIS.items():
            analysis.setdefault(key, value)

        # Clamp scores to 0–100
        for key in [
            "overall",
            "confidence",
            "friendliness",
            "respect",
            "clarity",
            "empathy",
        ]:
            analysis[key] = max(0, min(100, analysis[key]))

        # Save analysis
        add_analysis(analysis)

        return analysis

    except Exception as e:

        print("========== ANALYTICS ERROR ==========")
        print(e)

        return DEFAULT_ANALYSIS.copy()