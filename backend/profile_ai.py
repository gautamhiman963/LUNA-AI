import json
from backend.ai import generate_json
from backend.profile import get_profile, save_profile

def extract_profile_ai(message):

    print("===== extract_profile_ai CALLED =====")
    print(message)
def extract_profile_ai(message):
    """
    Uses AI to extract user profile information from a message
    and updates profile.json.
    """

    current_profile = get_profile()

    prompt = f"""
You are an information extraction assistant.

Current User Profile:
{json.dumps(current_profile, indent=2)}

User Message:
{message}

Extract ONLY these fields if mentioned:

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
- Do NOT return explanations.
- Do NOT use markdown.
- Do NOT wrap JSON inside ```json.
- Keep existing values if not mentioned.

Example:

{{
    "name": "Himanshu",
    "college": "Galgotias University",
    "goal": "Become an AI Engineer",
    "favorite_color": "",
    "favorite_movie": "",
    "hobbies": ["Cricket"],
    "birthday": "",
    "relationship_status": ""
}}
"""

    try:

        response = generate_json(prompt)

        print("\n========== RAW AI RESPONSE ==========")
        print(response)

        # Remove markdown if present
        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        profile = json.loads(response)

        print("\n========== PARSED PROFILE ==========")
        print(profile)

        save_profile(profile)

        return profile

    except Exception as e:

        print("\n========== PROFILE ERROR ==========")
        print(e)

        return current_profile