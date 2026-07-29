import json

from backend.ai import generate_json
from backend.profile import (
    get_profile,
    save_profile,
)

VALID_FIELDS = {
    "name",
    "college",
    "goal",
    "favorite_color",
    "favorite_movie",
    "hobbies",
    "birthday",
    "relationship_status",
}


def extract_profile_ai(message):
    """
    Extract user profile information using AI.
    """

    current_profile = get_profile()

    prompt = f"""
You are an information extraction assistant.

Current User Profile:

{json.dumps(current_profile, indent=2)}

User Message:

{message}

Extract ONLY these fields if mentioned.

Fields:

- name
- college
- goal
- favorite_color
- favorite_movie
- hobbies
- birthday
- relationship_status

Rules:

- Return ONLY valid JSON.
- Do NOT explain.
- Do NOT use markdown.
- Keep existing values if information is not mentioned.
"""

    try:

        response = generate_json(prompt)

        response = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        extracted = json.loads(response)

        updated_profile = current_profile.copy()

        for field, value in extracted.items():

            if field not in VALID_FIELDS:
                continue

            if value in ("", None, [], {}):
                continue

            updated_profile[field] = value

        save_profile(updated_profile)

        return updated_profile

    except Exception:

        return current_profile