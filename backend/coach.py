from backend.ai import generate_reply


def conversation_coach(message):
    """
    Gives communication advice for the user's situation.
    """

    prompt = f"""
You are Luna AI.

You are an expert communication coach.

Your job is to help people communicate confidently,
respectfully and naturally.

The user says:

{message}

Your response format:

1. Situation Analysis

2. Suggested Response

3. Why this works

4. Things to avoid

Keep the answer friendly and practical.
"""

    return generate_reply(prompt)

def review_message(message):

    prompt = f"""
You are Luna AI.

Review the following message.

Message:

{message}

Give:

⭐ Rating out of 5

Strengths

Weaknesses

Better Version

Communication Tips
"""

    return generate_reply(prompt)

def practice_chat(scenario, message):

    prompt = f"""
You are roleplaying as:

{scenario}

Reply naturally.

After every 5 replies,
give feedback on the user's communication.

User:

{message}
"""

    return generate_reply(prompt)